#!/usr/bin/env python3
"""Integrity checks for the PLEIADES contest dashboard.

Validates the embedded 55-record dataset against the official Excel workbook,
accounting identities, documented missing-value handling, and (when Chrome is
available) live rendering regressions for label overflow and regime bands.
"""

from __future__ import annotations

import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
PLEIADES = ROOT / "PLEIADES.html"
XLSX = ROOT / "Muhlenberg College Data Visualization Contest Dataset.xlsx"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
COMPANIES = ("Pfizer", "Moderna", "Merck", "Sanofi", "GSK")
YEARS = tuple(range(2015, 2026))
METRICS = (
    "Annual Revenue",
    "Cost of Goods Sold",
    "Employee Count",
    "Gross Profit",
    "Net Income",
    "R&D Expenses",
    "Stock Price",
)


class Failures(list):
    def check(self, cond: bool, message: str) -> None:
        if not cond:
            self.append(message)


def colrow(cell_ref: str) -> tuple[int, int]:
    match = re.match(r"([A-Z]+)(\d+)", cell_ref)
    if not match:
        raise ValueError(f"Bad cell ref: {cell_ref}")
    col = 0
    for ch in match.group(1):
        col = col * 26 + (ord(ch) - 64)
    return col, int(match.group(2))


def load_excel() -> dict[tuple[str, int], dict[str, float]]:
    excel: dict[tuple[str, int], dict[str, float]] = defaultdict(dict)
    with zipfile.ZipFile(XLSX) as zf:
        shared = []
        root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in root.findall("m:si", NS):
            shared.append("".join((t.text or "") for t in si.findall(".//m:t", NS)))

        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
        workbook = ET.fromstring(zf.read("xl/workbook.xml"))
        sheets = []
        for sheet in workbook.findall("m:sheets/m:sheet", NS):
            rid = sheet.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
            sheets.append((sheet.attrib["name"], "xl/" + rid_to_target[rid].lstrip("/")))

        for name, target in sheets:
            if name == "Long Form Data":
                continue
            grid = {}
            sheet_root = ET.fromstring(zf.read(target))
            max_r = max_c = 0
            for cell in sheet_root.findall("m:sheetData/m:row/m:c", NS):
                ref = cell.attrib.get("r")
                if not ref:
                    continue
                col, row = colrow(ref)
                max_r = max(max_r, row)
                max_c = max(max_c, col)
                value_el = cell.find("m:v", NS)
                if value_el is None or value_el.text is None:
                    continue
                raw = value_el.text
                if cell.attrib.get("t") == "s":
                    grid[(row, col)] = shared[int(raw)]
                else:
                    grid[(row, col)] = float(raw)

            header_row = None
            year_cols: dict[int, int] = {}
            for row in range(1, max_r + 1):
                found = {}
                for col in range(1, max_c + 1):
                    value = grid.get((row, col))
                    if isinstance(value, float) and 2015 <= value <= 2025:
                        found[col] = int(value)
                if len(found) >= 5:
                    header_row = row
                    year_cols = found
                    break
            if header_row is None:
                raise RuntimeError(f"No year header found on sheet {name}")

            for row in range(header_row + 1, max_r + 1):
                company = grid.get((row, 1))
                if company not in COMPANIES:
                    continue
                for col, year in year_cols.items():
                    excel[(company, year)][name] = grid.get((row, col))
    return excel


def load_raw_data(html: str) -> list[dict]:
    match = re.search(r"const RAW_DATA = (\[[\s\S]*?\n    \]);", html)
    if not match:
        raise RuntimeError("RAW_DATA block not found")
    return json.loads(match.group(1))


def find_chrome() -> str | None:
    for candidate in (
        os.environ.get("CHROME_PATH"),
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
    ):
        if not candidate:
            continue
        path = shutil.which(candidate) if os.path.sep not in candidate else candidate
        if path and os.path.exists(path):
            return path
    return None


def cdp_evaluate(chrome: str, file_url: str) -> dict:
    """Render the dashboard in headless Chrome and return layout measurements."""
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node.js is required for render checks")

    helper = r"""
const { spawn } = require('child_process');
const http = require('http');

const chrome = process.argv[2];
const fileUrl = process.argv[3];
const port = 9222 + Math.floor(Math.random() * 1000);

function getJson(url) {
  return new Promise((resolve, reject) => {
    http.get(url, res => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try { resolve(JSON.parse(data)); } catch (err) { reject(err); }
      });
    }).on('error', reject);
  });
}

(async () => {
  const proc = spawn(chrome, [
    '--headless=new', '--disable-gpu', '--no-sandbox',
    `--remote-debugging-port=${port}`,
    '--user-data-dir=' + process.argv[4],
    'about:blank'
  ], { stdio: 'ignore' });

  const deadline = Date.now() + 15000;
  let version;
  while (Date.now() < deadline) {
    try { version = await getJson(`http://127.0.0.1:${port}/json/version`); break; }
    catch { await new Promise(r => setTimeout(r, 150)); }
  }
  if (!version) throw new Error('Chrome DevTools endpoint did not start');

  const ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener('open', resolve);
    ws.addEventListener('error', reject);
  });

  let nextId = 0;
  const pending = new Map();
  const events = [];
  ws.addEventListener('message', ev => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result);
    } else if (msg.method) {
      events.push(msg);
    }
  });

  function send(method, params = {}, sessionId) {
    const id = ++nextId;
    const payload = { id, method, params };
    if (sessionId) payload.sessionId = sessionId;
    ws.send(JSON.stringify(payload));
    return new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
  }

  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Runtime.enable', {}, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Page.navigate', { url: fileUrl }, sessionId);

  const start = Date.now();
  let ready = false;
  while (Date.now() - start < 10000) {
    const result = await send('Runtime.evaluate', {
      expression: '!!document.querySelector("#panel-1 svg") && !!document.querySelector("#panel-6 svg")',
      returnByValue: true
    }, sessionId);
    if (result.result && result.result.value) { ready = true; break; }
    await new Promise(r => setTimeout(r, 100));
  }
  if (!ready) throw new Error('Dashboard panels did not render');

  const evaluated = await send('Runtime.evaluate', {
    expression: `(() => {
      const errors = [];
      const panels = {};
      for (let i = 1; i <= 6; i++) {
        const svg = document.querySelector('#panel-' + i + ' svg');
        panels[i] = svg ? svg.querySelectorAll('path,rect,text').length : 0;
      }
      const clipped = [];
      document.querySelectorAll('.chart-panel').forEach((panelEl, idx) => {
        const pr = panelEl.getBoundingClientRect();
        panelEl.querySelectorAll('svg text').forEach(t => {
          const r = t.getBoundingClientRect();
          if (r.right > pr.right + 0.75 || r.left < pr.left - 0.75) {
            clipped.push({ panel: idx + 1, text: t.textContent, overflowPx: +(r.right - pr.right).toFixed(2) });
          }
        });
      });
      const p1 = document.querySelector('#panel-1 svg');
      const yearX = {};
      [...p1.querySelectorAll('text')].forEach(t => {
        const map = { '2015': 2015, "'16": 2016, "'17": 2017, "'18": 2018, '2019': 2019, "'20": 2020, "'21": 2021, '2022': 2022, "'23": 2023, "'24": 2024, '2025': 2025 };
        if (map[t.textContent]) yearX[map[t.textContent]] = +t.getAttribute('x');
      });
      const dividers = [...p1.querySelectorAll('line')]
        .filter(l => l.getAttribute('stroke-dasharray') === '3,3')
        .map(l => +l.getAttribute('x1'));
      return { panels, clipped, yearX, dividers, title: document.title };
    })()`,
    returnByValue: true
  }, sessionId);

  const exceptions = events.filter(e => e.method === 'Runtime.exceptionThrown');
  console.log(JSON.stringify({
    value: evaluated.result.value,
    exceptions: exceptions.map(e => e.params.exceptionDetails && e.params.exceptionDetails.text)
  }));
  ws.close();
  proc.kill('SIGKILL');
})().catch(err => {
  console.error(err && err.stack ? err.stack : err);
  process.exit(1);
});
"""
    with tempfile.TemporaryDirectory() as tmp:
        helper_path = Path(tmp) / "render_check.js"
        helper_path.write_text(helper, encoding="utf-8")
        proc = subprocess.run(
            [node, str(helper_path), chrome, file_url, tmp],
            check=False,
            capture_output=True,
            text=True,
            timeout=40,
        )
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr.strip() or proc.stdout.strip() or "render check failed")
        return json.loads(proc.stdout)


def main() -> int:
    failures = Failures()

    failures.check(INDEX.exists() and PLEIADES.exists(), "Dashboard HTML files are missing")
    index_html = INDEX.read_text(encoding="utf-8")
    pleiades_html = PLEIADES.read_text(encoding="utf-8")
    failures.check(index_html == pleiades_html, "index.html and PLEIADES.html have drifted apart")

    raw = load_raw_data(index_html)
    failures.check(len(raw) == 55, f"Expected 55 RAW_DATA records, found {len(raw)}")

    excel = load_excel()
    failures.check(len(excel) == 55, f"Expected 55 Excel company-year records, found {len(excel)}")

    seen = set()
    for rec in raw:
        key = (rec["Company"], rec["Year"])
        seen.add(key)
        failures.check(key in excel, f"RAW_DATA record {key} is missing from the Excel workbook")
        if key not in excel:
            continue
        for metric in METRICS:
            html_val = rec.get(metric)
            excel_val = excel[key].get(metric)
            if html_val is None or excel_val is None or abs(float(html_val) - float(excel_val)) > 1e-6:
                failures.check(False, f"{key} {metric}: HTML={html_val} Excel={excel_val}")
        identity = abs(rec["Annual Revenue"] - (rec["Gross Profit"] + rec["Cost of Goods Sold"]))
        failures.check(identity < 1e-6, f"Accounting identity failed for {key}: delta={identity}")

    failures.check(seen == set(excel), "RAW_DATA company-year keys do not match the Excel workbook")

    moderna_2015 = next(r for r in raw if r["Company"] == "Moderna" and r["Year"] == 2015)
    failures.check(moderna_2015["Employee Count"] == 360, "Moderna 2015 headcount should remain the observed value 360")
    failures.check("isUnreported10K" in index_html, "Dashboard is missing Moderna 2015 unreported-value handling")
    failures.check("xScale(2019.5)" in index_html and "xScale(2022.5)" in index_html,
                   "Regime dividers should fall between 2019|2020 and 2022|2023")
    failures.check("file:///c:/Users/" not in (ROOT / "README.md").read_text(encoding="utf-8"),
                   "README still contains a local Windows file:// link")

    # Documented headline figures derived from the workbook
    by = {(r["Company"], r["Year"]): r for r in raw}
    shed = (
        by[("Pfizer", 2022)]["Annual Revenue"] - by[("Pfizer", 2025)]["Annual Revenue"]
        + by[("Moderna", 2022)]["Annual Revenue"] - by[("Moderna", 2025)]["Annual Revenue"]
    ) / 1000.0
    failures.check(abs(shed - 55.9) < 0.05, f"Pfizer+Moderna 2022-2025 revenue decline is {shed:.3f}B, not ~$55.9B")
    moderna_loss = sum(by[("Moderna", y)]["Net Income"] for y in (2023, 2024, 2025)) / 1000.0
    failures.check(abs(moderna_loss + 11.1) < 0.05, f"Moderna 2023-2025 net income is {moderna_loss:.3f}B, not ~-$11.1B")

    chrome = find_chrome()
    if chrome:
        file_url = INDEX.resolve().as_uri()
        try:
            render = cdp_evaluate(chrome, file_url)
        except Exception as exc:  # noqa: BLE001 - surface render failures as test failures
            failures.check(False, f"Render check failed: {exc}")
        else:
            failures.check(not render.get("exceptions"), f"Dashboard threw JavaScript exceptions: {render.get('exceptions')}")
            value = render["value"]
            for i in range(1, 7):
                failures.check(value["panels"].get(str(i), 0) > 10, f"Panel {i} did not render chart content")
            failures.check(not value["clipped"], f"Chart labels overflow their panel: {value['clipped']}")
            year_x = {int(k): v for k, v in value["yearX"].items()}
            dividers = value["dividers"]
            failures.check(len(dividers) >= 2, f"Expected regime divider lines, found {dividers}")
            if len(dividers) >= 2 and 2019 in year_x and 2020 in year_x and 2022 in year_x and 2023 in year_x:
                mid_2019_2020 = (year_x[2019] + year_x[2020]) / 2.0
                mid_2022_2023 = (year_x[2022] + year_x[2023]) / 2.0
                failures.check(abs(dividers[0] - mid_2019_2020) < 0.6,
                               f"First regime divider {dividers[0]} is not between 2019 and 2020 ({mid_2019_2020})")
                failures.check(abs(dividers[1] - mid_2022_2023) < 0.6,
                               f"Second regime divider {dividers[1]} is not between 2022 and 2023 ({mid_2022_2023})")
    else:
        print("Chrome not found; skipped live render checks.")

    if failures:
        print(f"FAILED ({len(failures)}):")
        for item in failures:
            print(f"  - {item}")
        return 1

    print("All dashboard integrity checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
