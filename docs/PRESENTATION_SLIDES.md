# FedEx Logistics EDA — Slide Deck Outline (8 Slides, ~5.5 Min)

**Presenter:** K.SUNEEL SAI  
> Designed to accompany [VIDEO_PRESENTATION_SCRIPT.md](VIDEO_PRESENTATION_SCRIPT.md) for the **Video Presentation (20 pts) + Fluency (5 pts)** rubric (**25% of total grade**).

---

## Slide 1 — Title & Overview *(0:00 – 0:30)*
- **Title:** FedEx Logistics — Supply Chain & Delivery History EDA
- **Subtitle:** Optimizing Delivery Timelines, Freight Costs & Risk Across 43 Countries (2006–2015)
- **Visual:** FedEx Logistics banner / airplane image
- **Key Metrics Strip:**
  - **10,324** Shipments | **33** Columns | **\$1.63B** Commodity Value
  - **73** Vendors | **87** Manufacturing Sites | **20** UBM Charts
- **Footer:** **K.SUNEEL SAI** · GitHub: `https://github.com/sunilsai8247/fedex-logistics-eda`

---

## Slide 2 — Business Context & Research Questions *(0:30 – 0:50)*
- **Goal:** Identify delivery bottlenecks, evaluate cost vs. reliability trade-offs, and guide data-driven supply chain decisions.
- **7 Core Questions Answered:**
  1. Do managing teams differ in on-time rate?
  2. Does shipment mode impact meeting scheduled delivery dates?
  3. Which countries experience the most delays?
  4. How does mode affect on-time frequency & cost per kg?
  5. Does PO-to-Scheduled lead time affect delivery outcome?
  6. Do Vendor INCO Terms / fulfillment channels drive delays?
  7. Does shipment weight drive insurance cost?
- **Visual:** Simple 3-step icon flow (`Audit & Clean → Explore & Test → Recommend`)

---

## Slide 3 — Data Quality Audit & Feature Engineering *(0:50 – 1:30)*
- **Chart to Paste:** *Missing Values vs. Hidden Text Placeholders* (Section 1 chart)
- **Bullets:**
  - **0 duplicates** and **0 corrupt scheduled/delivered dates** across 10,324 rows
  - Naive `isna()` misses thousands of embedded text placeholders:
    - `Weight`: **1,507** `"Weight Captured Separately"` + **2,445** `"See ASN/DN"`
    - `Freight`: **1,442** `"Included in Commodity"` + **239** `"Invoiced Separately"` + **2,445** `"See ASN/DN"`
    - `PO Sent Date`: **5,404** `"N/A - From RDC"` + **328** `"Date Not Captured"` (mixed formats)
    - `Insurance`: **287** blanks (median-imputed by Product Group; raw kept intact)
  - **Engineered KPIs:** `Delivery_Delay_Days`, `Delivery_Status`, `PO_to_Scheduled_Days`, `Freight_Per_Kg`, `Insurance_Pct_of_Value`

---

## Slide 4 — Overall Delivery Performance & Growth *(1:30 – 2:10)*
- **Charts to Paste:** *Chart 3* (Status + Delay distribution) & *Chart 6* / *Chart 17* (2006–2015 trend)
- **Bullets:**
  - **88.5%** On-Time or Early (**61.3%** exact on-time, **27.3%** early)
  - **11.5% Delayed** (**1,186 shipments**; avg **21.4 days**, median **12 days**, max **192 days**)
  - Commodity value scaled **~53×**: **\$4.8M (2006) → \$255.9M peak (2014)**
  - Delay rate peaked in **2011 (23.5%)**, recovered in **2012 (7.9%)**, stabilized at **11.8% (2015)**
  - `ARV` HIV medicines drive **82.8%** of shipments (**\$1.41B** value)

---

## Slide 5 — Headline Finding: `From RDC` Drives 78.2% of All Delays *(2:10 – 3:05)*
- **Charts to Paste:** *Chart 10* (INCO Term & Fulfillment Channel) + *Chart 16* (Mode × Channel interaction)
- **Big Callout Box:** **`From RDC` = 17.2% late (927 / 1,186 delays = 78.2%!) vs. `Direct Drop` = 5.3% late**
- **Bullets:**
  - Direct-drop INCO terms perform well: **`CIP` (0.4%)**, **`FCA` (1.0%)**, **`EXW` (5.0%)**, **`DDP` (8.0%)**
  - **Channel × Mode Surprise:**
    - `Direct Drop | Truck`: **1.2% late** vs. `From RDC | Truck`: **23.2% late** *(nearly 20× worse!)*
    - `Direct Drop | Air`: **5.1% late** vs. `From RDC | Air`: **15.9% late**
  - **Takeaway:** Upstream RDC staging/dispatch — not trucking itself — is the #1 root bottleneck

---

## Slide 6 — Mode Trade-Offs & Country Delay Hotspots *(3:05 – 4:05)*
- **Charts to Paste:** *Chart 8* (Mode stacked bar), *Chart 9a* (Plotly World Map), *Chart 13* (\$/kg boxplot)
- **Bullets:**
  - **Mode Reliability (Chi-Square `p < 0.001`):**
    - `Air`: **9.6% late** · **\$10.02/kg** (fastest, costliest)
    - `Air Charter`: **11.5% late** · **\$4.43/kg** (best value for heavy urgent loads)
    - `Truck`: **16.1% late** · **\$2.50/kg** | `Ocean`: **17.5% late** · **\$1.68/kg**
  - **Highest Delay Rates (n ≥ 100):** **Congo, DRC (24.9%)**, **Mozambique (18.4%)**, **Zambia (15.8%)**, **Zimbabwe (14.3%)**
  - **Highest Delay Volume:** **Nigeria (142)**, **Côte d'Ivoire (134)**
  - **Team Caveat (Q1):** `PMO - US` manages **99.4% (10,265)** of records — field offices (`n=57, 1, 1`) are too small to rank fairly

---

## Slide 7 — Lead Time, Suppliers & Insurance Drivers *(4:05 – 4:50)*
- **Charts to Paste:** *Chart 11* (Lead Time violin), *Chart 12* (Weight/Value vs. Insurance), *Chart 19* (Correlation heatmap)
- **Bullets:**
  - **Lead Time (Q5):** Delayed Direct Drop orders actually had **longer** scheduled lead times (median **108 days** vs. **92 days** on-time) — padding dates doesn't fix bottlenecks
  - **Insurance (Q7):** Correlates with Weight (**`r = 0.62`**), **but Commodity Value is the dominant driver (`r = 0.96`)**
  - **Supplier Concentration:** Top 5 Indian manufacturing sites handle **64.5%** of all shipments (**13.4%–17.6%** late); direct vendors `MYLAN` (0.6%), `HETERO` (0.7%), and `ABBVIE` (1.2%) set the benchmark

---

## Slide 8 — Prioritized Recommendations & Closing *(4:50 – 5:30)*
- **5 Actionable Recommendations (Priority Order):**
  1. **Critical:** Re-engineer **`From RDC`** warehouse picking, staging, and dispatch handoffs
  2. **High:** Deploy corridor playbooks (buffer stock + pre-clearance) in **DRC, Mozambique, Zambia, Zimbabwe, Nigeria & Côte d'Ivoire**
  3. **High:** Shift heavy urgent cargo from `Air` (**\$10.02/kg**) to **`Air Charter` (\$4.43/kg)**
  4. **Medium:** Benchmark punctual direct vendors (`MYLAN`, `HETERO`, `ABBVIE`) & diversify manufacturing hubs
  5. **Medium:** Enforce clean data capture (weight, freight, PO dates) & budget insurance from **cargo value**
- **Closing:** Thank you! Full notebook, charts & documentation: `github.com/sunilsai8247/fedex-logistics-eda`
