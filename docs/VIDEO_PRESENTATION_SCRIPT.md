# Video Presentation Script & Slide Guide (5–6 Minutes)

**Presenter:** K.SUNEEL SAI  
> **Why this matters:** In the project evaluation rubric, **Video Presentation (20 pts)** + **Fluency & Grammatical Accuracy (5 pts)** account for **25% of your total grade**.

---

## Recommended Slide / Screen Flow (7 Slides, ~5.5 min)

| Slide | Topic | Time | What to Show on Screen |
| :- | :--- | :- | :--- |
| 1 | Title & Business Context | 0:30 | Project title, dataset scale (10,324 rows, \$1.63B) |
| 2 | Data Audit & Cleaning Quirks | 0:45 | Hidden placeholders chart (from Section 1) |
| 3 | Overall Delivery Performance | 0:45 | Chart 3 (Status + Delay distribution) & Chart 6 (2006–2015 growth) |
| 4 | Headline Discovery: RDC vs Direct Drop | 1:00 | Chart 10 (INCO/Channel) & Chart 16 (Mode × Channel interaction) |
| 5 | Modes, Costs & Country Hotspots | 1:00 | Chart 8 (Mode), Chart 9 (World Map), Chart 13 (\$/kg) |
| 6 | Lead Time & Insurance Insights | 0:45 | Chart 11 (PO Lead Time), Chart 12 (Weight vs Value vs Insurance) |
| 7 | Business Recommendations & Close | 0:45 | Section 5 priority table + Conclusion |

---

## Word-for-Word Narration Script

### 1. Opening & Business Context *(0:00 – 0:30)*
> "Hello everyone, my name is **K. Suneel Sai**. Today I am presenting my Exploratory Data Analysis of the **SCMS Delivery History Dataset**, framed around **FedEx Logistics**. The dataset covers **10,324 global pharmaceutical shipments** across **33 columns** from **2006 to 2015**, representing **\$1.63 billion** in commodity value delivered to **43 countries**. My goal was to identify the key drivers of delivery delays, evaluate freight cost-efficiency, and provide actionable recommendations to optimize supply chain performance."

### 2. Data Quality & Wrangling *(0:30 – 1:15)*
> "Before visualizing the data, I went beyond a standard null check and audited embedded text placeholders. While pandas initially shows missing values only in insurance, dosage, and shipment mode, thousands of records hide status strings inside numeric and date fields — such as `'Weight Captured Separately'`, `'Freight Included in Commodity Cost'`, `'N/A - From RDC'`, and **2,445 consolidated `'See ASN/DN'` cross-references**. Rather than dropping those rows and losing valuable shipment history, I preserved the raw columns, parsed mixed date formats safely, classified freight billing types, median-imputed the 287 blank insurance entries, and engineered KPIs like delivery delay days, lead time, and freight cost per kilogram."

### 3. Big-Picture Performance & Growth *(1:15 – 2:00)*
> "Looking at the big picture, **88.5% of shipments (9,138)** arrived on time or early — 61.3% on the exact scheduled date and 27.3% early. The remaining **11.5% (1,186 shipments)** were delayed, with an **average delay of 21.4 days**, a median of 12 days, and a worst-case delay of **192 days**. Over time, total commodity value grew dramatically from under **\$5 million in 2006** to a peak of **\$255.9 million in 2014**, with delays spiking to **23.5% in 2011**, recovering to **7.9% in 2012**, and stabilizing at **11.8% in 2015**."

### 4. Headline Finding: `From RDC` vs. `Direct Drop` *(2:00 – 3:00)*
> "Answering the research question on **vendor INCO terms** uncovered the biggest insight of the project. Shipments fulfilled through **Regional Distribution Centers (`N/A - From RDC`)** represent 52% of all volume, yet they generate **78.2% of all delayed shipments — 927 out of 1,186** — with a **17.2% delay rate**. In contrast, `Direct Drop` shipments are only **5.3% delayed** (`CIP` 0.4%, `FCA` 1.0%, `EXW` 5.0%, `DDP` 8.0%). When we cross **fulfillment channel with shipment mode**, the contrast is even sharper: **Direct Drop truck shipments are only 1.2% delayed**, whereas **From RDC truck shipments are 23.2% delayed** — nearly twenty times worse! This proves the bottleneck is the upstream RDC staging and dispatch process, not just trucking itself."

### 5. Mode Trade-Offs & Country Hotspots *(3:00 – 4:00)*
> "Comparing shipment modes statistically using a Chi-Square test (`p < 0.001`), **Air** is the most reliable mode at **9.6% delayed**, followed by **Air Charter (11.5%)**, **Truck (16.1%)**, and **Ocean (17.5%)**. However, reliability comes at a price: `Air` costs a median **\$10.02 per kilogram** — roughly **six times Ocean (\$1.68/kg)** and **four times Truck (\$2.50/kg)**. `Air Charter` at **\$4.43/kg** offers a strong middle ground for heavier urgent loads. Geographically, among countries with at least 100 shipments, delay rates peak in **Congo, DRC (24.9%)**, **Mozambique (18.4%)**, **Zambia (15.8%)**, and **Zimbabwe (14.3%)**, while **Nigeria (142)** and **Côte d'Ivoire (134)** have the highest total count of delayed shipments. Also, note that for the team-management question, **PMO - US handles 99.4%** of records, so field-office percentages should not be over-interpreted."

### 6. Lead Time & Insurance Cost Drivers *(4:00 – 4:45)*
> "Two more findings stood out. First, on Direct Drop orders with valid PO dates, delayed shipments actually had **longer** scheduled lead times — a median of **108 days versus 92 days** for on-time orders — showing that simply adding calendar buffer days does not prevent delays. Second, heavier shipments do incur higher insurance costs (**Pearson `r = 0.62`**), confirming our initial assumption. However, **Line Item Value** is almost perfectly linear with insurance (**`r = 0.96`**), meaning insurance budgets should be forecasted from **commodity value**, not weight alone."

### 7. Recommendations & Closing *(4:45 – 5:30)*
> "To achieve FedEx Logistics' objectives, I recommend five prioritized actions:
> 1. **Audit and streamline `From RDC` dispatch workflows** — our single highest-ROI lever.
> 2. **Deploy corridor-specific buffer stock and customs pre-clearance** in DRC, Mozambique, Zambia, Zimbabwe, Nigeria, and Côte d'Ivoire.
> 3. **Use `Air Charter` strategically** to consolidate heavy urgent freight and cut unit costs.
> 4. **Benchmark punctual direct vendors** like Mylan and Hetero while diversifying away from 64.5% manufacturing concentration in five Indian sites.
> 5. **Standardize weight, freight, and PO-date capture** to eliminate reporting blind spots.
>
> All code, charts, and documentation are available in my GitHub repository. Thank you for watching!"

---

## Delivery Checklist for Full 25/25 Marks
- Speak calmly and clearly at a steady pace (avoid reading monotonically).
- Record your screen directly in Colab or Slides at **1080p** with a quiet microphone.
- Aim for **5 to 6 minutes** — crisp, confident, and focused on **business insights**, not reading every line of code.
- Briefly verify pronunciation of: *Côte d'Ivoire*, *Incoterms*, *antiretroviral (ARV)*, *Chi-Square*, *Mann-Whitney U*.
