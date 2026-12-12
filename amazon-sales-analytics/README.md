# Amazon Sales Analytics: how much of the order value is really revenue?

An end-to-end analysis of 250 orders (February to early April 2025) with Python and a four-page Power BI report.

## Business problem
A sales total that mixes completed, pending and cancelled orders overstates performance. The project asks: what is actually completed, what drives order value, and where do orders fail to complete?

## Key results
| KPI | Value |
|---|---:|
| Orders / units | 250 / 714 |
| Gross order value (USD assumed) | 243,845 |
| Completed revenue | 88,530 (36.3%) |
| Pending / cancelled value | 90,285 / 65,030 |
| Completion / cancellation rate (by orders) | 35.2% / 30.8% |
| Average completed order | 1,006.02 |

- 39 February orders (50,560) were still Pending when the data ends.
- Payment method is associated with status (p = 0.004); Gift Card orders complete least often.
- Three products give 76% of gross value.

Details: [business insights](reports/business_insights.md), [data quality](reports/data_quality_report.md).

## Dashboard
Pages: Executive Overview, Category & Location, Trends & Fulfilment, Product Performance.

Screenshots: to be added in `docs/screenshots/` (see the instructions there).

Improvements over the first version: all visuals now read one typed table, so slicers filter everything; a saved "Cancelled" slicer selection that skewed the sales card was cleared; revenue is split by status; consistent theme, synced slicers and page navigation.

## Dataset
`data/raw/amazon_sales_data_2025.csv`: one row per order.

| Column | Meaning |
|---|---|
| Order ID | Unique order key |
| Date | Order date (DD-MM-YY) |
| Product, Category | 10 products in 5 categories |
| Price, Quantity, Total Sales | Unit price, units, price x quantity |
| Customer Name, Customer Location | 10 names, 10 US cities |
| Payment Method | 5 methods |
| Status | Completed, Pending, Cancelled |

## Method
Load as text, validate, type and derive fields, explore, then test status against five dimensions with chi-square and show 95% Wilson intervals on cancellation rates.

## Tools
Python (pandas, SciPy, Matplotlib), Jupyter, Power BI Desktop, Power Query.

## Run it
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/data_cleaning.py
python src/analysis.py
jupyter notebook notebooks/data_analysis.ipynb
```

## Open the report
Open `dashboard/dashboard.pbix` in Power BI Desktop (Windows). The data is imported, so it opens without the CSV. Refresh needs the source paths changed under Transform data > Data source settings, because the queries point to the original author's local files.

## Structure
```
data/        raw and cleaned CSV
src/         cleaning and analysis scripts
notebooks/   data_analysis.ipynb
dashboard/   dashboard.pbix, theme, design notes, optional DAX
reports/     quality report, insights, validation values, figures
docs/        screenshots
```

## Limitations
- The data appears synthetic; source and licence are not stated.
- About two months of data: no seasonality or forecasting.
- No cost, profit, refund or cancellation-reason fields.
- Small groups (16 to 60 orders) give wide uncertainty.

## Future improvements
A single star schema with a marked date table, stored DAX measures, a longer history, and cancellation reasons.
