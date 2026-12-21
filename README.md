# FedEx Logistics — Supply Chain & Delivery History EDA

Exploratory Data Analysis (EDA) of the global **SCMS Delivery History Dataset** (`10,324` shipments × `33` columns, `2006–2015`, **\$1.63B** in commodity value) framed in the business context of **FedEx Logistics**.

This project audits hidden data-quality issues, answers all **7 core architecture research questions**, delivers **20 UBM-structured visualizations** across Matplotlib, Seaborn, and interactive Plotly (10+ chart types), validates findings with statistical hypothesis tests, and concludes with prioritized operational recommendations.

---

## Key Headline Findings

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
| **Insurance Driver** | Weight correlation **`r = 0.6172`**; **Line Item Value** correlation **`r = 0.9614`** |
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
│   └── GITHUB_PUSH_GUIDE.md                # Step-by-step Git push & Colab run instructions
├── .gitignore
├── requirements.txt
└── README.md
```

---

## How to Run

### Option 1: Google Colab *(Recommended)*
1. Upload `notebooks/FedEx_Logistics_EDA.ipynb` to [Google Colab](https://colab.research.google.com/) (or open it directly from your GitHub repo via `File → Open notebook → GitHub`).
2. Upload `data/SCMS_Delivery_History_Dataset.csv` into Colab's `/content/` pane (or let the notebook's `files.upload()` prompt ask for it automatically).
3. Click **`Runtime → Run all`**.

### Option 2: Local Jupyter
```bash
git clone https://github.com/sunilsai8247/fedex-logistics-eda.git
cd fedex-logistics-eda
pip install -r requirements.txt
jupyter notebook notebooks/FedEx_Logistics_EDA.ipynb
```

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
- **Matplotlib & Seaborn** — Static statistical visualizations (18+ charts)
- **Plotly** — Interactive world choropleth, YoY combo chart, and 4D bubble plot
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
