# FedEx Logistics — Supply Chain & Delivery History EDA

**Author:** **K.SUNEEL SAI**  
**GitHub:** [https://github.com/sunilsai8247/fedex-logistics-eda](https://github.com/sunilsai8247/fedex-logistics-eda)  
**Dataset:** `SCMS_Delivery_History_Dataset.csv` (`10,324` rows × `33` columns, `2006-05-02` to `2015-12-31`, **\$1.63B** commodity value)

## Quick Start — How to Run

- **Google Colab *(1-click, no upload needed)*:** Open [FedEx_Logistics_EDA.ipynb in Colab](https://colab.research.google.com/github/sunilsai8247/fedex-logistics-eda/blob/main/notebooks/FedEx_Logistics_EDA.ipynb) → click **Connect** → **`Runtime → Run all`**. *(Automatically fetches the CSV from this public repository if not present locally.)*
- **Local Jupyter:**
  ```bash
  git clone https://github.com/sunilsai8247/fedex-logistics-eda.git
  cd fedex-logistics-eda
  pip install -r requirements.txt
  jupyter notebook notebooks/FedEx_Logistics_EDA.ipynb
  ```

---

## Project Overview

Exploratory Data Analysis (EDA) of the global **SCMS Delivery History Dataset** framed in the business context of **FedEx Logistics**. **Every numeric insight, subgroup breakdown, ranking, statistical test, and recommendation inside the notebook is computed dynamically from the data at runtime** — if the CSV changes, the written insights update automatically.

- **20 UBM Visualizations** (`17` Matplotlib/Seaborn static charts + `3` interactive Plotly charts; Chart 9 pairs a Plotly choropleth map with a top-10 bar, so `21` visual panels total).
- **Strict Data Validation & Range Checks (`validate_scms_data()`):** Flags true NaNs, hidden text placeholders, consolidated `See ASN/DN` references, zero values, weights `> 100,000 kg`, negative PO lead times (`4` rows), and negative recording lags (`3` rows).
- **Subgroup Breakdown:** Goes beyond the headline **88.5%** on-time/early rate to expose hidden risk concentrations across channels, transport modes, countries, product groups, and years.

---

## Key Verified Findings *(Recomputed Dynamically in the Notebook)*

| Metric / Finding | Verified Value |
| :--- | :--- |
| Total Shipments | **10,324** (0 duplicate IDs, 43 countries, 73 vendors, 87 sites) |
| Total Commodity Value | **\$1,627,584,457.29** (~\$1.63B; 82.8% ARV HIV medications) |
| On-Time or Early Deliveries | **88.5%** (61.3% exact on-time, 27.3% early) |
| Delayed Deliveries | **11.5%** (1,186 late; avg **21.4 days**, median **12.0 days**, max **192 days**) |
| **#1 Bottleneck: `From RDC` Channel** | **17.2% delay rate** — drives **78.2% of ALL delays (927 / 1,186)** vs. **5.3%** for `Direct Drop` |
| **`Mode × Channel` Interaction** | `From RDC \| Truck`: **23.2% late** vs. `Direct Drop \| Truck`: **1.2% late** |
| **Cost vs. Reliability Trade-off** | `Air`: **9.6% late** (\$10.02/kg) · `Air Charter`: **11.5% late** (\$4.43/kg) · `Truck`: **16.1% late** (\$2.50/kg) · `Ocean`: **17.5% late** (\$1.68/kg) |
| **Top High-Risk Corridors (n ≥ 100)** | **Congo, DRC (24.9%)**, **Mozambique (18.4%)**, **Zambia (15.8%)**, **Zimbabwe (14.3%)** |
| **Insurance Driver** | Raw numeric Weight vs. Insurance **`r = 0.6172`** (`n = 6,177`); **Line Item Value** vs. Insurance **`r = 0.9614`** (`n = 10,037`) |
| **Team Imbalance Caveat** | `PMO - US` accounts for **99.4% (10,265)** of records — field office sample sizes are too small for broad ranking |

---

## Repository Structure

```text
fedex_logistics_eda/
├── data/
│   └── SCMS_Delivery_History_Dataset.csv   # Raw dataset (10,324 rows x 33 cols)
├── notebooks/
│   └── FedEx_Logistics_EDA.ipynb           # Complete Colab-ready 20-chart EDA notebook
├── src/
│   └── eda_utils.py                        # Reusable data loading, auditing & wrangling module
├── docs/
│   ├── DATA_DICTIONARY.md                  # Full 33-column + engineered feature reference
│   ├── VIDEO_PRESENTATION_SCRIPT.md        # 5–6 min script & slide guide (25% rubric weight)
│   ├── PRESENTATION_SLIDES.md              # 8-slide deck outline matched to the video script
│   └── GITHUB_PUSH_GUIDE.md                # Step-by-step Git push & Colab run instructions
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Scope & Limitations *(What This Analysis Is — and Isn't — Good For)*
- **Good for:** Pinpointing operational bottlenecks (`From RDC` vs. `Direct Drop`), comparing transport mode cost-vs-reliability trade-offs, spotting high-risk destination corridors, benchmarking direct vendors, and fixing data-hygiene blind spots.
- **Not good for:** Ranking `Managed By` teams fairly (`PMO - US` accounts for **99.4%** of rows; field offices have `n = 57, 1, 1`), proving causation (observational historical data with no customs, weather, or lane-distance logs), or summing raw `Weight`/`Freight` across multi-line `See ASN/DN` rows without respecting `First Line Designation == 'Yes'`.
- **Clipped plot views:** Chart 3 clips delivery variance display at `±90` days and Chart 13 clips `Freight/kg` display at `≤ \$50/kg` (**416** of 6,174 rows > \$50/kg are excluded from the visual only — **all** rows remain in summary statistics).

---

## Core Architecture Questions Answered
1. Are shipments managed by specific teams (`PMO - US` vs. field offices) more likely to arrive on time? *(Chart 7)*
2. Does shipment mode influence meeting the scheduled delivery date? *(Chart 8 + Chi-Square)*
3. Do certain countries experience more delays than others? *(Chart 9 — Interactive Choropleth)*
4. How does shipment mode impact the frequency of on-time deliveries? *(Chart 8 & Chart 13)*
5. Does `PO Sent to Vendor → Scheduled Delivery` lead time differ between on-time and delayed shipments? *(Chart 11 + Mann-Whitney U)*
6. Does vendor `INCO Term` impact delivery performance? *(Chart 10 + Chi-Square)*
7. Are heavier shipments more likely to incur higher `Line Item Insurance (USD)`? *(Chart 12 — Pearson & Spearman)*

---

## Tech Stack
- **Python 3.10+**
- **Pandas & NumPy** — Data cleaning, auditing, feature engineering, aggregations
- **Matplotlib & Seaborn** — Static statistical visualizations (**17** of the 20 charts, plus Chart 9b bar panel)
- **Plotly** — Interactive visualizations (**3** charts: Chart 9a world choropleth, Chart 17 YoY combo chart, Chart 18 4D bubble plot)
- **SciPy** — Chi-Square, Mann-Whitney U, Pearson, and Spearman statistical tests

---

## Prioritized Business Recommendations
1. **Audit & re-engineer `From RDC` warehouse/staging handoffs** (single highest-leverage fix: 78.2% of all delays).
2. **Deploy corridor playbooks** (buffer stock + customs pre-clearance) in Congo DRC, Mozambique, Zambia, Zimbabwe, Nigeria, and Côte d'Ivoire.
3. **Shift heavy urgent cargo from `Air` (\$10.02/kg) to `Air Charter` (\$4.43/kg)** where consolidation is viable.
4. **Benchmark punctual direct vendors** (`MYLAN`, `HETERO`, `ABBVIE`) and diversify manufacturing away from 64.5% concentration in 5 Indian sites.
5. **Enforce structured data capture** for weight, freight, PO dates, and blank insurance fields; budget insurance from **cargo value** (`r = 0.96`).

---

## Next Steps After Pushing
1. Open `notebooks/FedEx_Logistics_EDA.ipynb` in Google Colab, click **`Runtime → Run all`**, and use **`File → Save a copy in GitHub`** so reviewers can preview every chart directly on GitHub!
2. Record your 5–6 minute video walkthrough using [docs/VIDEO_PRESENTATION_SCRIPT.md](docs/VIDEO_PRESENTATION_SCRIPT.md).
