# Car Survey Analysis — Project Documentation

**Topic:** Effect of Electric & Hybrid Vehicles on the Gasoline Car Market
**Respondents:** 111 local car dealers
**Data source:** Google Forms → Excel export
**File:** `سوق السيارات في 2026  (Responses).xlsx`

---

## Project Structure

```
car_survey/
│
├── سوق السيارات في 2026  (Responses).xlsx   ← raw data
│
├── analysis.py               ← loads data, translates all columns, prints frequency counts
├── chart_horizontal_bar.py   ← horizontal bar charts for all 18 questions
├── chart_vertical_bar.py     ← vertical bar charts for all 18 questions
├── chart_donut.py            ← donut charts for all 18 questions
├── chart_stacked_bar.py      ← stacked bar charts for all 18 questions
├── fix_q3.py                 ← special handling for Q3 (multi-select question)
├── chart_crosstab.py         ← cross-tabulation heatmaps (experience vs key questions)
│
└── charts/
    ├── horizontal_bar/       ← 18 PNGs
    ├── vertical_bar/         ← 18 PNGs
    ├── donut/                ← 18 PNGs
    ├── stacked_bar/          ← 18 PNGs
    ├── q3_fixed/             ← 4 PNGs (Q3 split into individual counts)
    └── crosstab/             ← 4 heatmap PNGs
```

---

## Data Structure

The dataset has 111 rows and 19 columns: 1 timestamp column and 18 survey questions, all originally in Arabic.

| Column Index | Variable Name | Question |
|---|---|---|
| 1 | experience | Years of experience in car trading |
| 2 | demand_drop | Did EV/hybrid spread reduce demand for fuel cars? |
| 3 | consumer_categories | Which categories consume EV/hybrid cars the most? *(multi-select)* |
| 4 | regions | Where is EV/hybrid consumption concentrated? |
| 5 | prices_high | Are EV/hybrid prices high relative to their value? |
| 6 | profits_higher | Are EV/hybrid profits higher than fuel cars? |
| 7 | fuel_prices_dropped | Did EV/hybrid spread cause fuel car prices to drop? |
| 8 | payment_method | Most common payment method for EV/hybrid cars |
| 9 | easier_to_supply | Which is easier to source and supply to customers? |
| 10 | easier_to_inspect | Which is easier to inspect when buying/selling? |
| 11 | more_expensive_maintenance | Which is more expensive to maintain? |
| 12 | needs_more_daily_checkup | Which requires more daily inspection? |
| 13 | problems_ev | Post-sale problems with EV/hybrid customers |
| 14 | problems_fuel | Post-sale problems with fuel car customers |
| 15 | customer_satisfaction_ev | Customer satisfaction after buying EV/hybrid |
| 16 | ev_safer | Do EV/hybrid cars provide higher safety for consumers? |
| 17 | fuel_trade_worthwhile | Is fuel car trading still worth it? |
| 18 | fuel_market_ending | Will the fuel car market end in the next 10 years? |

---

## Scripts Explained

### `analysis.py`
The foundation of the project. It:
- Loads the Excel file with pandas
- Maps every Arabic answer to its English translation using `.map()` dictionaries
- Prints frequency counts (how many dealers chose each answer) for all 18 questions

All other scripts import or reuse the same translation dictionaries defined here.

---

### `chart_horizontal_bar.py` / `chart_vertical_bar.py` / `chart_donut.py` / `chart_stacked_bar.py`
These four scripts each generate one chart per question (18 charts each = 72 charts total), saved as PNG files. Each chart shows:
- The translated answer options on the axes
- The count of dealers who chose each answer
- The percentage of total respondents labeled on each bar/slice

The four styles exist so you can choose whichever looks best for each question in the final report.

---

### `fix_q3.py`
Q3 (consumer categories) is a **multi-select** question — dealers could pick more than one category. This means the raw data contains combination answers like `"Employees, Companies & Institutions"` as a single string.

This script splits every combination into its individual components and counts each category independently, giving a true picture of how often each category was mentioned. It saves 4 chart styles specifically for Q3 into `charts/q3_fixed/`.

---

### `chart_crosstab.py`
Performs **cross-tabulation**: instead of just counting overall responses, it groups dealers by experience level and shows how each group answered the key questions.

It generates 4 heatmap charts:

| File | Question |
|---|---|
| `demand_drop_heatmap.png` | Did EV spread cause a drop in fuel car demand? |
| `profits_higher_heatmap.png` | Are EV/hybrid profits higher than fuel cars? |
| `fuel_trade_worthwhile_heatmap.png` | Is fuel car trading still worthwhile? |
| `fuel_market_ending_heatmap.png` | Will the fuel car market end in 10 years? |

Each heatmap has:
- **Rows** = experience groups (1–10 yrs, 11–20 yrs, 21–30 yrs, 30+ yrs)
- **Columns** = answer options
- **Cell value** = percentage of that experience group who chose that answer
- **Color scale** = yellow (low %) → red (high %), making patterns immediately visible

---

## How to Run

> Activate the virtual environment first in every new terminal:
> ```bash
> cd /mnt/c/dev/car_survey
> source venv/bin/activate
> ```

Run scripts in this order:

```bash
# 1. Verify data loads and translations work
python analysis.py

# 2. Generate all basic charts (pick any or all styles)
python chart_horizontal_bar.py
python chart_vertical_bar.py
python chart_donut.py
python chart_stacked_bar.py

# 3. Fix Q3 multi-select
python fix_q3.py

# 4. Generate cross-tabulation heatmaps
python chart_crosstab.py
```

---

## Key Findings

### Demand & Market Sentiment
- **102 / 111 dealers** say the spread of EVs/hybrids caused a moderate or large drop in fuel car demand
- **81 / 111** believe EV spread caused fuel car prices to drop
- **57 / 111** think the fuel market will decline but not end within the next 10 years

### Profitability
- **63 / 111** think EV/hybrid profits are higher than fuel car profits
- Most common EV payment method: **installments with down payment** (62 / 111)

### Operational Differences
- **Fuel cars** are easier to inspect and easier to source/supply
- **EVs/hybrids** are more expensive to maintain and require more daily checkups

### Consumer Categories (Q3 — after fix)
- Top EV/hybrid buyers: **Companies & institutions** and **Employees**

---

## Libraries Used

| Library | Purpose |
|---|---|
| `pandas` | Loading Excel data, translations, frequency counts, cross-tabulations |
| `matplotlib` | Generating all bar, donut, and heatmap charts |
| `openpyxl` | Excel file reading backend for pandas |
| `plotly` | Available but not used in final scripts |
