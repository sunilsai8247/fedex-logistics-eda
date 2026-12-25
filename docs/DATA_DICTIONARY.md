# Data Dictionary — SCMS Delivery History Dataset

**Author:** K.SUNEEL SAI  
Source file: `data/SCMS_Delivery_History_Dataset.csv`  
Dimensions: **10,324 rows × 33 columns** (`2006-05-02` to `2015-12-31`, 0 duplicate `ID`s)

| # | Column Name | Type | Description | Special Values / Cleaning Notes |
| :- | :--- | :--- | :--- | :--- |
| 1 | `ID` | Integer | Unique identifier for each shipment line item | 10,324 unique values; no nulls |
| 2 | `Project Code` | Categorical | Project or initiative code tied to the shipment | 142 unique codes |
| 3 | `PQ #` | Categorical | Price Quotation reference number | 1,236 unique IDs + `Pre-PQ Process` (2,681) |
| 4 | `PO / SO #` | Categorical | Purchase Order or Sales Order reference | 6,233 unique orders |
| 5 | `ASN/DN #` | Categorical | Advanced Shipment Notice or Delivery Note reference | 7,030 unique references (matches `First Line Designation == 'Yes'`) |
| 6 | `Country` | Categorical | Destination country for the shipment | 43 countries (e.g., South Africa, Nigeria, Côte d'Ivoire) |
| 7 | `Managed By` | Categorical | Team managing the project | `PMO - US` (10,265), `South Africa Field Office` (57), `Ethiopia` (1), `Haiti` (1) |
| 8 | `Fulfill Via` | Categorical | Fulfillment channel | `From RDC` (5,404) or `Direct Drop` (4,920) |
| 9 | `Vendor INCO Term` | Categorical | Incoterms defining delivery & cost responsibility | 8 values; `N/A - From RDC` (5,404) matches `From RDC` fulfillment |
| 10 | `Shipment Mode` | Categorical | Mode of transportation | `Air`, `Truck`, `Air Charter`, `Ocean`, plus `N/A` (360 → standardized to `Unknown`) |
| 11 | `PQ First Sent to Client Date` | Date (string) | Date PQ was first sent to client | 763 dates + `Pre-PQ Process` (2,476) + `Date Not Captured` (205) |
| 12 | `PO Sent to Vendor Date` | Date (string) | Date PO was sent to vendor | Mixed formats (`MM/DD/YY`, `D-Mon-YY`) + `N/A - From RDC` (5,404) + `Date Not Captured` (328) |
| 13 | `Scheduled Delivery Date` | Date | Planned delivery date | 2006–2015; no missing/invalid dates |
| 14 | `Delivered to Client Date` | Date | Actual delivery date to client | Used with Scheduled date to compute `Delivery_Delay_Days` |
| 15 | `Delivery Recorded Date` | Date | Date delivery was recorded in system | Used to compute `Recording_Lag_Days` |
| 16 | `Product Group` | Categorical | High-level product family | `ARV` (8,550), `HRDT` (1,728), `ANTM` (22), `ACT` (16), `MRDT` (8) |
| 17 | `Sub Classification` | Categorical | Detailed product classification | 6 categories (Adult, Pediatric, HIV test, etc.) |
| 18 | `Vendor` | Categorical | Supplier / vendor name | 73 unique vendors |
| 19 | `Item Description` | Categorical | Full item description | 184 unique descriptions |
| 20 | `Molecule/Test Type` | Categorical | Active molecule or diagnostic test type | 86 unique values |
| 21 | `Brand` | Categorical | Product brand name | 48 brands (e.g., Generic, Determine, Aluvia) |
| 22 | `Dosage` | Categorical | Dosage strength (where applicable) | `N/A` (1,736, mainly test kits → `Not Applicable`) |
| 23 | `Dosage Form` | Categorical | Physical form delivered | 17 forms (Tablet, Test kit, Oral suspension, etc.) |
| 24 | `Unit of Measure (Per Pack)` | Integer | Number of units per pack | 31 distinct values |
| 25 | `Line Item Quantity` | Integer | Total packs/units shipped | 5,065 distinct values |
| 26 | `Line Item Value` | Float | Total commodity value of the line item (USD) | Sum = \$1,627,584,457.29 |
| 27 | `Pack Price` | Float | Price per pack (USD) | 1,175 distinct values |
| 28 | `Unit Price` | Float | Price per individual unit (USD) | 183 distinct values |
| 29 | `Manufacturing Site` | Categorical | Location where the item was manufactured | 87 sites + `Not Applicable` (12) |
| 30 | `First Line Designation` | Categorical | Indicates primary shipment line (`Yes`/`No`) | `Yes` (7,030), `No` (3,294) — key to avoiding double-counting |
| 31 | `Weight (Kilograms)` | Numeric (string) | Shipment weight in kg | 6,372 numeric + `Weight Captured Separately` (1,507) + `See ASN*` (508) + `See DN*` (1,937) |
| 32 | `Freight Cost (USD)` | Numeric (string) | Freight/shipping cost in USD | 6,198 numeric + `Freight Included in Commodity Cost` (1,442) + `Invoiced Separately` (239) + `See ASN*` (508) + `See DN*` (1,937) |
| 33 | `Line Item Insurance (USD)` | Float | Insurance cost for the line item (USD) | 10,037 numeric + 287 blank/NaN (sum = \$2,410,060.61) |

## Engineered Features (Created in `wrangle_scms_data()`)

| Column | Formula / Logic | Purpose |
| :--- | :--- | :--- |
| `Weight_kg_num` | `pd.to_numeric(..., errors='coerce')` | Clean numeric weight preserving raw column |
| `Freight_USD_num` | `pd.to_numeric(..., errors='coerce')` | Clean numeric freight cost preserving raw column |
| `Freight_Status` | Categorizes numeric vs included/separate/consolidated | Transparent cost reporting |
| `Insurance_Imputed_USD` | Product-group median imputation of 287 blanks | Complete numeric series for multivariate plots |
| `Delivery_Delay_Days` | `(Delivered_Date - Scheduled_Date).dt.days` | Positive = late, 0 = on-time, negative = early |
| `Delivery_Status` | `Early` / `On-Time` / `Delayed` | Target status for delivery performance charts |
| `Is_Delayed` | `1` if `Delivery_Delay_Days > 0` else `0` | Binary flag for delay-rate aggregations & tests |
| `PO_to_Scheduled_Days` | `(Scheduled_Date - PO_Sent_Date).dt.days` | Lead time window (Direct Drop orders only) |
| `Recording_Lag_Days` | `(Recorded_Date - Delivered_Date).dt.days` | Administrative recording lag |
| `Scheduled_Year` / `Quarter` / `Month` | Extracted from `Scheduled_Date` | Time-series and seasonality analysis |
| `Freight_Per_Kg` | `Freight_USD_num / Weight_kg_num` | Unit shipping cost efficiency (when weight > 0) |
| `Insurance_Pct_of_Value` | `100 * Line Item Insurance / Line Item Value` | Insurance rate relative to cargo value |
