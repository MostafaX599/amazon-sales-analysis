# Data quality report

Rows: 250 raw, 250 cleaned. Columns: 11 raw, 17 cleaned.

| Check | Before | After |
|---|---:|---:|
| Missing values (cells) | 0 | 0 |
| Duplicate rows | 0 | 0 |
| Duplicate Order IDs | 0 | 0 |
| Unparseable dates | 0 | 0 |
| Non-numeric price, quantity or total | 0 | 0 |
| Non-positive price, quantity or total | 0 | 0 |
| Total differs from Price x Quantity | 0 | 0 |
| Text with leading/trailing spaces (cells) | 0 | 0 |
| Products mapped to more than one category | 0 | 0 |
| Products with more than one price | 0 | 0 |

## Cleaning decisions

- `Date` was text in `DD-MM-YY` form. It is parsed with an explicit format so day and month cannot be swapped.
- `Price`, `Quantity` and `Total Sales` are cast to integers with `errors='raise'`, so bad input stops the pipeline.
- Text fields are trimmed. No category spellings needed merging.
- No rows were removed and no values imputed, because no check found a reason to.
- High order totals were kept: each one equals price x quantity.
- `Order ID` is kept as given; a numeric `Order Number` is added for sorting.
- `Completed Sales` is zero for Pending and Cancelled orders, so they cannot be counted as revenue by accident.

## What these checks cannot tell you

- Whether the records are real. Each of the 10 customer names appears in 8 to 10 different cities, which suggests synthetic or simulated data.
- The currency, the source and the licence: none is stated in the file.
- Why orders are Pending or Cancelled: there is no reason, fulfilment or payment-result field.
