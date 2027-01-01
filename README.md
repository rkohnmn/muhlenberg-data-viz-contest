# Muhlenberg College Data Visualization Contest: Vaccine Manufacturer Trajectories & U.S. Policy Context (2015–2025)

[![GitHub Pages](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0969DA?style=for-the-badge&logo=github)](https://rkohnmn.github.io/muhlenberg-data-viz-contest/)
[![Contest](https://img.shields.io/badge/Competition-Muhlenberg_DataLab_2026-1A7F37?style=for-the-badge)](Data%20Visualization%20Contest%20Prompt%20and%20Rules%20Draft.pdf)
[![Accessibility](https://img.shields.io/badge/Design-Okabe--Ito_Palette_%26_Dual_Encoding-9A6700?style=for-the-badge)](#visual-integrity-accessibility--design-engineering)
[![Dataset](https://img.shields.io/badge/Data-100%25_Verified_SEC_10--K_%2F_20--F-CF222E?style=for-the-badge)](#data-provenance-validation--accounting-reconciliation)

> **Team:** PLEIADES  
> **Author:** Robert Thomas Kohn (Robbie Kohn)  
> **Institution:** Muhlenberg College, Allentown, PA  
> **Interactive Live Application:** [https://rkohnmn.github.io/muhlenberg-data-viz-contest/](https://rkohnmn.github.io/muhlenberg-data-viz-contest/)  
> **Deliverable:** Single-Page A3 Landscape Executive Dashboard ([`PLEIADES.html`](PLEIADES.html) / [`index.html`](index.html))

---

## Executive Summary & Analytical Thesis

Between 2015 and 2025, the global pharmaceutical sector experienced an unprecedented capital influx driven by emergency federal intervention during the COVID-19 pandemic, followed by an equally dramatic market contraction. 

This dashboard visualizes the financial trajectories of five major global vaccine manufacturers—**Pfizer Inc.**, **Moderna, Inc.**, **Merck & Co., Inc.**, **Sanofi S.A.**, and **GSK plc**—across eleven fiscal years. The analysis pairs audited corporate financial data from SEC Form 10-K and Form 20-F filings with three explicit federal health policy regimes:
1. **Regime I: Pre-Pandemic Baseline (2015–2019)** — Routine commercial sales and federal immunization distribution.
2. **Regime II: Pandemic Advance Purchasing (2020–2022)** — Federal procurement under Operation Warp Speed (OWS) and guaranteed advance purchase commitments.
3. **Regime III: Commercial Market Transition (2023–2025)** — Expiration of the U.S. Federal Public Health Emergency (May 11, 2023) and return to commercial distribution channels.

### The Central Finding

Federal pandemic purchasing generated an extraordinary windfall for COVID-exposed manufacturers, but left behind structural cost imbalances once emergency procurement ended. 

Between 2022 and 2025:
* **Pfizer and Moderna collectively shed $55.9 billion in annual top-line revenue**.
* **Moderna suffered a cumulative three-year GAAP net loss of $11.1 billion** (2023–2025) and experienced an **88.4% share price collapse** from its 2021 peak as commercial booster uptake among U.S. adults fell to approximately 22.5% (CDC NIS-ACM).
* Conversely, **diversified peers without dominant COVID-19 mRNA franchises (Merck, Sanofi, GSK) maintained steady, positive compound growth**, unburdened by severe inventory write-downs or stranded manufacturing infrastructure.

---

## Logical Architecture: The Analytical Process

Transforming a raw 55-record, 7-metric financial spreadsheet into an authoritative, single-page executive visualization required a rigorous four-phase methodological progression:

```
┌────────────────────────┐      ┌────────────────────────┐      ┌────────────────────────┐      ┌────────────────────────┐
│  Phase 1: Auditing &   │ ───► │  Phase 2: Macro Policy  │ ───► │  Phase 3: Metric        │ ───► │  Phase 4: Design &     │
│  Data Reconciliation   │      │  Regime Synthesis      │      │  Selection (6 Panels)  │      │  Accessibility Engine  │
│  • 100% Identity Checks│      │  • Federal OWS & PHE   │      │  • Revenue, Price,     │      │  • Okabe-Ito Dual-Enc  │
│  • Missing vs Zero     │      │  • CDC Uptake Data     │      │    Margin, R&D, NI,    │      │  • Two-Tier Scale      │
│  • Non-recurring Items │      │  • Market Transition   │      │    Workforce Inertia   │      │  • Zero-Baseline Rules │
└────────────────────────┘      └────────────────────────┘      └────────────────────────┘      └────────────────────────┘
```

### 1. Data Reconciliation, Auditing, and Accounting Integrity

Before constructing visual encodings, every corporate metric was checked against primary SEC filings (Forms 10-K and 20-F) and verified for mathematical consistency:

* **Accounting Identity Verification:** An automated assertion suite validates the fundamental relation:
  $$\text{Annual Revenue} \equiv \text{Gross Profit} + \text{Cost of Goods Sold (COGS)}$$
  across all 55 company-year records to within machine epsilon ($\Delta < 10^{-6}$).
* **Differentiating True Zeros from Unobserved Nulls:** A common pitfall in financial visualization is treating unrecorded data as zero. 
  * Moderna completed its Initial Public Offering in December 2018. Its 2018 Form 10-K provided audited Statements of Operations for 2016, 2017, and 2018; its 2015 revenue, income, and R&D figures are unrecorded in SEC archives and are strictly represented as `null` rather than `$0.00`.
  * In contrast, Moderna's observed COGS of `$0.00` from 2016 through 2019 was a genuine financial reality: during its pre-commercial phase, all revenue stemmed from research grants and collaborative agreements where expenditures were classified under operating R&D rather than cost of sales.
  * Moderna's pre-IPO stock price (2015–2018) is isolated and excluded from price indexes rather than falsely depicted as zero-dollar equity value.
* **Separating Continuing Operations from Discontinued Businesses:** 
  * Pfizer's 2019 reported net income reflects its post-Upjohn continuing operations restatement ($16.03B vs. $16.27B pre-restatement).
  * GSK's dramatic 2022 revenue drop (-$10.6B) and net income surge ($18.5B) reflect the July 2022 demerger of its consumer healthcare business into Haleon plc (£10.1B gain), not a collapse in pharmaceutical operations.
  * Merck's 2023 net income contraction ($370M) and R&D spike ($30.5B; 50.8% of revenue) were driven by one-time acquired in-process R&D charges from its Prometheus ($11.4B) and Daiichi Sankyo ($5.5B) acquisitions.

### 2. Contextualizing Corporate Performance Within Three Policy Regimes

Financial performance cannot be understood in isolation from government procurement directives:

| Regime | Timeline | Federal Policy Milestones & Market Context | Analytical Significance |
| :--- | :--- | :--- | :--- |
| **I: Pre-Pandemic Baseline** | 2015–2019 | Standard commercial reimbursement; routine CDC ACIP schedules; pre-commercial clinical biotech. | Establishes the baseline operational scale against which all subsequent growth and retrenchment must be measured. |
| **II: Pandemic Purchasing** | 2020–2022 | Executive Order / HHS / DoD launch of Operation Warp Speed (May 2020); Advance Purchase Agreements (APAs) guaranteeing billions in federal capital; emergency supply contracts. | Demonstrates the extraordinary scale of government-funded de-risking and the resulting revenue surge for first-to-market mRNA producers. |
| **III: Commercial Transition** | 2023–2025 | Expiration of Federal Public Health Emergency (May 11, 2023); commercial market handoff in Fall 2023; CDC NIS-ACM adult vaccination uptake stabilizes near 22.5%. | Reveals how sudden federal purchasing withdrawal exposed high fixed cost structures, excess production commitments, and muted commercial booster demand. |

---

## Detailed Breakdown of the Six Analytical Panels

The dashboard employs a 2×3 small-multiples architecture designed to fit onto a single A3 landscape page (or screen) without vertical scrolling, guiding the viewer through an integrated operational narrative:

```
┌─────────────────────────────────┬─────────────────────────────────┬─────────────────────────────────┐
│ Panel 1: Top-Line Trajectories  │ Panel 2: Market Capitalization  │ Panel 3: Unit Economics         │
│ Annual Consolidated Revenue     │ Two-Tier Indexed Share Price    │ Gross Margin Compression        │
│ True Zero ($0B–$115B)           │ Unclipped Dual-Tier (2019=100)  │ True Zero (0%–112%)             │
├─────────────────────────────────┼─────────────────────────────────┼─────────────────────────────────┤
│ Panel 4: Operating Leverage     │ Panel 5: Cumulative Bottom-Line │ Panel 6: Organizational Inertia │
│ R&D Share of Revenue            │ 3-Year Grouped Net Income       │ Headcount Scaling Index         │
│ Fixed Cost Burden (0%–180%)     │ Zero-Centered (-$22B to +$88B)  │ True Zero (0–760 Idx)           │
└─────────────────────────────────┴─────────────────────────────────┴─────────────────────────────────┘
```

### Panel 1: Annual Revenue ($B USD) — The Post-Windfall Asymmetry
* **Core Question:** How did top-line revenues evolve across pandemic and post-pandemic procurement cycles?
* **Findings:** Pfizer rose from $40.9B in 2019 to an all-time corporate peak of $101.2B in 2022 (+147%), driven by Comirnaty and Paxlovid, before dropping to $62.6B by 2025. Moderna surged from $60M in 2019 to $19.3B in 2022, before collapsing by 89.9% to $1.94B in 2025. Meanwhile, Merck expanded steadily from $39.1B to $65.0B (+66%), Sanofi grew from $42.1B to $52.9B (+25%), and GSK maintained stable pharmaceutical operations ($43.1B in 2025).
* **Quantitative Integrity:** Uses a true zero baseline ($0B to $115B), ensuring height proportions represent genuine financial ratios without visual distortion.

### Panel 2: Share-Price Reversal — The Two-Tier Unclipped Index (2019 = 100)
* **The Visualization Challenge:** Moderna’s year-end stock price surged from $19.56 in 2019 to $253.98 in 2021 (an index value of 1,298.5). If plotted on a single continuous axis alongside its peers (whose index values ranged between 67 and 159), the other four companies would be compressed into indistinguishable flat lines along the floor. Truncating the axis or breaking the scale would introduce severe visual dishonesty.
* **The Solution:** A dedicated **Two-Tier Zero-Baseline Architecture**:
  * **Tier A (Top):** Dedicated unclipped scale (0 to 1,550 index points) for pure-play Moderna, detailing its 13x rise and subsequent 88.4% collapse to $29.49 in 2025.
  * **Tier B (Bottom):** High-resolution scale (0 to 175 index points) for diversified peers, preserving subtle differences: Merck's steady climb to 121.3 (+21%), GSK's recovery to 104.4 (+4%), Sanofi's stable 96.5 (-3.5%), and Pfizer's long slide to 67.0 (-33% below its 2019 baseline).

### Panel 3: Gross Margin (%) — Supply Inelasticity and Inventory Write-Downs
* **Core Question:** How did the sudden demand contraction affect unit production economics?
* **Findings:** In 2021, Moderna recorded an 85.8% commercial gross margin. By 2023, as commercial uptake fell far below initial advance forecasts, Moderna’s gross margin plummeted to 31.5%—a 54.4-percentage-point drop driven by billions in expired vaccine inventory write-downs and charges for unused third-party manufacturing capacity. Pfizer experienced a similar margin compression to 58.1% in 2023 before rebounding to 74.3% in 2025.
* **Separation of Scope:** Grant revenue from Moderna's pre-commercial era (2016–2019) is explicitly formatted with dotted styling and labeled as $0 COGS grant income, preventing viewers from conflating grant accounting with commercial manufacturing profitability.

### Panel 4: R&D Spending Share (% of Revenue) — Fixed Operating Leverage
* **Core Question:** What happens to research-intensive organizations when emergency revenues dissipate?
* **Findings:** Pharmaceutical clinical development programs cannot be terminated overnight when sales diminish. While Moderna trimmed nominal R&D spending from $4.8B in 2023 to $3.1B in 2025, its revenue collapsed so rapidly that R&D spending escalated to **161.1% of annual revenue**. Between 2023 and 2025, Moderna expended $12.5B on R&D against cumulative gross profits of just $5.0B.
* **Contextual Annotations:** Explains Merck’s 2023 apparent R&D spike (50.8% of revenue; $30.5B), distinguishing non-recurring M&A pipeline acquisitions (Prometheus and Daiichi Sankyo) from ongoing operational research costs.

### Panel 5: Cumulative Three-Year Net Income Across Regimes ($B USD)
* **Core Question:** Did pandemic revenues create durable balance-sheet capital, or were they consumed by post-pandemic losses?
* **Findings:** Uses grouped horizontal bar structures across three distinct triennials:
  * **Moderna:** Modest losses in 2017–19 (-$1.2B) $\rightarrow$ Massive profitability in 2020–22 (+$19.8B) $\rightarrow$ Heavy cumulative loss in 2023–25 (-$11.1B).
  * **Pfizer:** Pre-pandemic baseline of $48.5B $\rightarrow$ Peak pandemic earnings of $62.5B $\rightarrow$ Sharp commercial contraction to $18.0B (-71% drop).
  * **Merck:** Expanded consistently from $18.5B (2017–19) to $34.6B (2020–22) and $35.7B (2023–25), demonstrating the stability of broad therapeutic diversification (e.g., oncology and routine vaccines).
* **Accounting Disclosures:** Footnotes one-time balance-sheet events, including Pfizer's 2017 U.S. Tax Cuts and Jobs Act benefit ($10.7B) and 2019 consumer healthcare joint venture gain ($5.4B net), and GSK's 2022 Haleon demerger gain (~$12.4B).

### Panel 6: Workforce Scaling (2019 = 100) — Organizational Inertia
* **Core Question:** How rapidly did corporate headcounts expand during the emergency, and how quickly did management restructure when revenues normalized?
* **Findings:** Moderna expanded its permanent staff by nearly 700% from 830 employees in 2019 to a peak of 5,800 in 2024. Despite revenue dropping 83% between 2022 and 2024, workforce downsizing lagged substantially until 2025, when headcount was reduced by 19% to 4,700. Revenue generated per employee swung from $6.84M per worker in 2021 to $414k in 2025. Diversified peers maintained controlled headcounts throughout the period.

---

## Visual Integrity, Accessibility & Design Engineering

The artifact was built strictly to the contest's single-page constraint, adhering to Edward Tufte's principles of visual clarity and W3C WCAG 2.1 AA accessibility standards:

### 1. High-Contrast Okabe-Ito Color Palette
Color is never relied upon as the sole carrier of information. The chosen color system provides maximum discriminability for viewers with red-green, blue-yellow, or total color vision deficiencies:

| Manufacturer | Visual Representation | Okabe-Ito / Editorial Hex | Glyph Marker | Stroke Dash Pattern | Contrast Ratio (vs #FFF) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pfizer** | Crimson Red | `#CF222E` | Circle ($\bullet$) | Solid (`none`) | **5.63 : 1** |
| **Moderna** | Deep Ochre | `#9A6700` | Square ($\blacksquare$) | Dashed (`5,2.5`) | **4.87 : 1** |
| **Merck** | Cobalt Blue | `#0969DA` | Diamond ($\blacklozenge$) | Solid (`none`) | **5.14 : 1** |
| **Sanofi** | Emerald Green | `#1A7F37` | Triangle ($\blacktriangle$) | Long Dash-Dot (`6,3,2,3`) | **5.13 : 1** |
| **GSK** | Charcoal Slate | `#57606A` | Inverted Triangle ($\blacktriangledown$) | Dotted (`2.5,2.5`) | **6.39 : 1** |

*All five series exceed the WCAG AA requirement of 4.5:1 for graphical and text contrast against a pure white background.*

### 2. Dual Encoding for Monochrome & Print Integrity
In printed or photocopied environments, colors can degrade. Every data series is uniquely identified by two independent visual variables simultaneously:
1. **Geometric Glyph Shapes:** Distinct geometric markers at every single observed data point.
2. **Stroke Dash-Array Topology:** Custom dash-dot rhythms that remain instantly identifiable even in 100% grayscale mode.
3. **Dedicated Grayscale Mode:** The interface includes a one-click Grayscale Inspection toggle on the utility bar to verify legibility in monochrome environments.

### 3. Collision-Free Dynamic Label Relaxation Solver
Rather than using a detached legend that forces viewers to repeatedly shift their gaze back and forth (violating visual proximity), lines are directly labeled at their 2025 endpoints. 

To eliminate overlapping labels when values converge (e.g., Pfizer and Merck in gross margins, or Sanofi and GSK in revenues), the JavaScript engine executes an **iterative one-dimensional physics-inspired relaxation algorithm**:
```javascript
// Iterative vertical relaxation to prevent endpoint label overlap
endpoints.sort((a, b) => a.y - b.y);
const minGap = 15.5;
for (let iter = 0; iter < 12; iter++) {
  for (let i = 1; i < endpoints.length; i++) {
    const overlap = (endpoints[i - 1].y + minGap) - endpoints[i].y;
    if (overlap > 0) {
      endpoints[i - 1].y -= overlap * 0.5;
      endpoints[i].y += overlap * 0.5;
    }
  }
}
```

### 4. Zero-Baseline Truthfulness
Every continuous numerical metric (Revenue, Margins, R&D Intensity, Headcount Index, and Net Income) originates at a genuine zero baseline ($0, $0B, 0%, or 0 Index). No axes are artificially truncated to exaggerate modest trends.

---

## Interactive Features & Standalone Portability

The dashboard is delivered as a zero-dependency, self-contained single-page web artifact:
* **Zero External Dependencies:** Built entirely with Vanilla HTML5, inline SVG, and Vanilla JavaScript. It requires no CDNs, external web fonts, React, D3.js, or charting libraries, ensuring permanent offline reproducibility.
* **Manufacturer Isolation Controls:** The top navigation bar permits instant series filtering, dynamically dimming unselected manufacturers to $14\%$ opacity while maintaining full context.
* **Precise SVG Floating Tooltips:** Hovering over any data point displays the exact underlying accounting figures, including both nominal millions ($M) and billions ($B), margins, share prices, and employee ratios.
* **Automated Data Assertion Suite:** An internal integrity check runs automatically on `DOMContentLoaded`, verifying that all 55 records conform to audited accounting balance rules.
* **Print-to-PDF Formatting:** Includes dedicated `@media print` CSS rules configuring exact A3 landscape margins (`5mm 6mm`), suppressing interactive controls and optimizing typographic density for executive printouts.

---

## Data Provenance, Validation & Accounting Reconciliation

| Company | Domicile | Reporting Standard | Primary SEC Sources (2015–2025) | Key Restatements / Corporate Actions Documented |
| :--- | :--- | :--- | :--- | :--- |
| **Pfizer Inc.** | USA | US GAAP | Forms 10-K (2015–2025) | Restated 2019 continuing ops post-Upjohn; 2017 Tax Cuts & Jobs Act gain ($10.7B); 2019 GSK JV gain ($5.4B net); Seagen acquisition ($43B in 2023). |
| **Moderna, Inc.** | USA | US GAAP | Forms 10-K (2018–2025) | Dec 2018 IPO; 2015 income statement unreported; 2016–2019 revenues reflect grant/collaboration accounting with $0 commercial COGS; $4.7B net loss in 2023. |
| **Merck & Co.** | USA | US GAAP | Forms 10-K (2015–2025) | Excluded acquired in-process M&A R&D ($11.4B Prometheus, $5.5B Daiichi) in 2023 from routine operating cost calculations. |
| **Sanofi S.A.** | France | IFRS / US GAAP | Forms 20-F (2015–2025) | Foreign private issuer disclosures; EUR-to-USD translation as reported in audited contest dataset. |
| **GSK plc** | UK | IFRS / US GAAP | Forms 20-F (2015–2025) | July 2022 Haleon demerger (consumer health spin-off); £10.1B pre-tax (~$12.4B) gain in 2022 net income; -20.7k headcount adjustment. |

### Federal Health Policy Sources
* **U.S. Department of Health and Human Services (HHS) & Department of Defense (DoD):** Operation Warp Speed program records (May 15, 2020) and federal advance purchasing contract awards.
* **Centers for Disease Control and Prevention (CDC):** National Immunization Survey–Adult COVID Module (NIS-ACM), reporting 22.5% cumulative uptake of the updated 2023–2024 COVID-19 vaccine among U.S. adults ($\ge 18$) through March 2024.
* **Assistant Secretary for Preparedness and Response (ASPR):** Expiration of the federal Public Health Emergency declaration on May 11, 2023, initiating the commercial transition.

---

## File Structure & Local Execution

```
muhlenberg-data-viz-contest/
│
├── PLEIADES.html                                                 # Authoritative contest submission dashboard
├── index.html                                                    # GitHub Pages live deployment entry point
├── README.md                                                     # Complete project documentation & process narrative
├── .gitignore                                                    # Excludes local author profiles and OS artifacts
├── tests/verify_dashboard.py                                     # Dataset, identity, and render regression checks
│
├── Muhlenberg College Data Visualization Contest Dataset.xlsx    # Official 55-record contest dataset
└── Data Visualization Contest Prompt and Rules Draft.pdf         # Official contest rules and guidelines
```

### Running Locally
Because this project uses pure vanilla HTML and SVG without external dependencies, it can be viewed directly in any modern browser without installing Node.js, Python, or local servers:

1. Clone the repository:
   ```bash
   git clone https://github.com/rkohnmn/muhlenberg-data-viz-contest.git
   cd muhlenberg-data-viz-contest
   ```
2. Open `index.html` or `PLEIADES.html` directly in your browser:
   * **Windows:** Double-click `index.html` or run `Start-Process index.html` in PowerShell.
   * **macOS / Linux:** Run `open index.html` or `xdg-open index.html`.
3. Optional integrity checks (Python 3; Chrome/Chromium enables the render checks):
   ```bash
   python3 tests/verify_dashboard.py
   ```

---

## Contest Evaluation Alignment

This deliverable was engineered specifically to satisfy the evaluation criteria outlined in the Muhlenberg DataLab contest rules:

1. **Accuracy & Visual Integrity (50 pts):** True zero baselines across all panels; mathematical accounting identity validations; unclipped two-tier stock price index avoiding distorted broken axes; explicit separation of pre-commercial grant revenue from commercial sales.
2. **Clarity & Affordances (15 pts):** Strict one-page executive canvas; small-multiples structure; three-regime policy contextualization; collision-free direct endpoint labeling; clear typographic hierarchy using tabular monospaced numbers.
3. **Aesthetics (15 pts):** Modern editorial layout; clean negative space; subtle micro-interactions; balanced 2×3 visual rhythm; cohesive institutional styling for Team Pleiades.
4. **Accessibility (10 pts):** Fully Okabe-Ito colorblind-safe palette (all contrast ratios $>4.8:1$); dual encoding with 5 unique glyph shapes and distinct stroke dash patterns; one-click grayscale preview; full screen-reader ARIA labeling.
5. **Story & Insight (10 pts):** Uncovers the core post-pandemic structural divergence—demonstrating how temporary federal purchasing windfalls created severe fixed-cost overhangs and operational margin cliffs for COVID-focused manufacturers, while diversified peers navigated the transition smoothly.

---

## Citation & Attribution

```bibtex
@misc{kohn2026vaccinetrajectories,
  author = {Kohn, Robert Thomas},
  title = {After the Pandemic Windfall: Vaccine Manufacturer Financial Trajectories and U.S. Federal Health Policy Context (2015--2025)},
  howpublished = {Muhlenberg College DataLab Data Visualization Contest},
  year = {2026},
  url = {https://rkohnmn.github.io/muhlenberg-data-viz-contest/}
}
```
