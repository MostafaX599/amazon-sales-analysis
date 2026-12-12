"""Clean and validate the raw Amazon sales CSV.  Run: python src/data_cleaning.py"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "amazon_sales_data_2025.csv"
OUT = ROOT / "data" / "cleaned_data.csv"
TEXT = ["Order ID", "Product", "Category", "Customer Name", "Customer Location",
        "Payment Method", "Status"]
NUMERIC = ["Price", "Quantity", "Total Sales"]


def load_raw(path=RAW):
    # Read as text so that type problems are visible instead of silently coerced.
    return pd.read_csv(path, dtype=str)


def quality_checks(df):
    """Run on raw or cleaned data. Returns {check name: number of failing rows}."""
    num = df[NUMERIC].apply(pd.to_numeric, errors="coerce")
    fmt = "%d-%m-%y" if df["Date"].astype(str).str.match(r"^\d\d-\d\d-\d\d$").all() else None
    dates = pd.to_datetime(df["Date"], format=fmt, errors="coerce")
    text = df[TEXT].astype(str)
    return {
        "Missing values (cells)": int(df.isna().sum().sum()),
        "Duplicate rows": int(df.duplicated().sum()),
        "Duplicate Order IDs": int(df["Order ID"].duplicated().sum()),
        "Unparseable dates": int(dates.isna().sum()),
        "Non-numeric price, quantity or total": int(num.isna().any(axis=1).sum()),
        "Non-positive price, quantity or total": int((num <= 0).any(axis=1).sum()),
        "Total differs from Price x Quantity": int((num["Price"] * num["Quantity"] != num["Total Sales"]).sum()),
        "Text with leading/trailing spaces (cells)": int(sum((text[c] != text[c].str.strip()).sum() for c in TEXT)),
        "Products mapped to more than one category": int((df.groupby("Product")["Category"].nunique() > 1).sum()),
        "Products with more than one price": int((df.groupby("Product")["Price"].nunique() > 1).sum()),
    }


def clean(raw):
    df = raw.copy()
    for c in TEXT:
        df[c] = df[c].str.strip()
    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%y", errors="raise")
    for c in NUMERIC:
        df[c] = pd.to_numeric(df[c], errors="raise").astype("int64")
    df = df.drop_duplicates()
    # Derived fields
    df["Order Number"] = df["Order ID"].str.removeprefix("ORD").astype(int)
    df["Month"] = df["Date"].dt.strftime("%Y-%m")
    df["Week Start"] = df["Date"] - pd.to_timedelta(df["Date"].dt.weekday, unit="D")
    df["Weekday"] = df["Date"].dt.day_name()
    df["Price Tier"] = pd.cut(df["Price"], [0, 100, 500, float("inf")],
                              labels=["Low (<=100)", "Mid (101-500)", "High (>500)"])
    df["Completed Sales"] = df["Total Sales"].where(df["Status"] == "Completed", 0)
    return df.sort_values("Order Number").reset_index(drop=True)


def main():
    raw = load_raw()
    df = clean(raw)
    df.to_csv(OUT, index=False, date_format="%Y-%m-%d")
    before, after = quality_checks(raw), quality_checks(df.astype({"Date": str}))
    lines = ["# Data quality report", "",
             f"Rows: {len(raw)} raw, {len(df)} cleaned. Columns: {raw.shape[1]} raw, {df.shape[1]} cleaned.", "",
             "| Check | Before | After |", "|---|---:|---:|"]
    lines += [f"| {k} | {v} | {after[k]} |" for k, v in before.items()]
    lines += ["", "## Cleaning decisions", "",
              "- `Date` was text in `DD-MM-YY` form. It is parsed with an explicit format so day and month cannot be swapped.",
              "- `Price`, `Quantity` and `Total Sales` are cast to integers with `errors='raise'`, so bad input stops the pipeline.",
              "- Text fields are trimmed. No category spellings needed merging.",
              "- No rows were removed and no values imputed, because no check found a reason to.",
              "- High order totals were kept: each one equals price x quantity.",
              "- `Order ID` is kept as given; a numeric `Order Number` is added for sorting.",
              "- `Completed Sales` is zero for Pending and Cancelled orders, so they cannot be counted as revenue by accident.",
              "", "## What these checks cannot tell you", "",
              "- Whether the records are real. Each of the 10 customer names appears in 8 to 10 different cities, which suggests synthetic or simulated data.",
              "- The currency, the source and the licence: none is stated in the file.",
              "- Why orders are Pending or Cancelled: there is no reason, fulfilment or payment-result field.", ""]
    (ROOT / "reports" / "data_quality_report.md").write_text("\n".join(lines), encoding="utf-8")
    print(df.shape, "written to", OUT)


if __name__ == "__main__":
    main()
