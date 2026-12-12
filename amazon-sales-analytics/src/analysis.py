"""KPIs, segment tables, statistical checks and figures.  Run: python src/analysis.py"""
from pathlib import Path
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "reports" / "figures"
ORDER = ["Completed", "Pending", "Cancelled"]
COLORS = {"Completed": "#1F7A5C", "Pending": "#E8A33D", "Cancelled": "#C2483D"}
NAVY = "#232F3E"


def load():
    return pd.read_csv(ROOT / "data" / "cleaned_data.csv", parse_dates=["Date", "Week Start"])


def kpis(df):
    by = df.groupby("Status")["Total Sales"].sum()
    done = df[df["Status"] == "Completed"]
    return {
        "Orders": len(df),
        "Units": int(df["Quantity"].sum()),
        "Gross order value": int(df["Total Sales"].sum()),
        "Completed revenue": int(by.get("Completed", 0)),
        "Pending value": int(by.get("Pending", 0)),
        "Cancelled value": int(by.get("Cancelled", 0)),
        "Completed orders": len(done),
        "Completed average order value": round(done["Total Sales"].mean(), 2),
        "Completion rate %": round(100 * len(done) / len(df), 1),
        "Cancellation rate %": round(100 * (df["Status"] == "Cancelled").mean(), 1),
    }


def wilson(k, n, z=1.96):
    """95% confidence interval for a proportion, in percent."""
    p = k / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return round(100 * (mid - half), 1), round(100 * (mid + half), 1)


def segment(df, col):
    g = df.groupby(col).agg(Orders=("Order ID", "count"), Units=("Quantity", "sum"),
                            Gross=("Total Sales", "sum"), Completed=("Completed Sales", "sum"))
    cancelled = df[df["Status"] == "Cancelled"].groupby(col).size()
    g["Cancel %"] = (100 * cancelled.reindex(g.index, fill_value=0) / g["Orders"]).round(1)
    ci = [wilson(cancelled.get(i, 0), n) for i, n in g["Orders"].items()]
    g["Cancel 95% CI"] = [f"{lo}-{hi}" for lo, hi in ci]
    return g.sort_values("Gross", ascending=False)


def independence_tests(df):
    """Chi-square test of Status against each dimension (are the differences more than noise?)."""
    rows = []
    for col in ["Category", "Product", "Customer Location", "Payment Method", "Price Tier"]:
        table = pd.crosstab(df[col], df["Status"])
        chi2, p, dof, expected = stats.chi2_contingency(table)
        n = table.to_numpy().sum()
        v = (chi2 / (n * (min(table.shape) - 1))) ** 0.5
        rows.append({"Status vs": col, "chi2": round(chi2, 2), "dof": dof, "p-value": round(p, 3),
                     "Cramer's V": round(v, 3), "Min expected count": round(expected.min(), 1)})
    return pd.DataFrame(rows)


def figures(df):
    plt.rcParams.update({"figure.dpi": 130, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titleweight": "bold", "axes.titlelocation": "left"})
    out = {}

    def save(fig, name):
        fig.tight_layout()
        fig.savefig(FIG / f"{name}.png")
        out[name] = fig

    fig, ax = plt.subplots(figsize=(7, 4))
    s = df.groupby("Status")["Total Sales"].sum()[ORDER]
    bars = ax.bar(s.index, s.values, color=[COLORS[i] for i in s.index])
    ax.bar_label(bars, labels=[f"{v:,.0f}\n({v / s.sum():.0%})" for v in s.values])
    ax.set_ylim(0, s.max() * 1.2)
    ax.set_title("How much of the order value is actually completed?")
    save(fig, "01_value_by_status")

    for col, name, title in [("Category", "02_category_value", "Which categories carry the value?"),
                             ("Product", "03_product_value", "Which products carry the value?")]:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        t = pd.crosstab(df[col], df["Status"], values=df["Total Sales"], aggfunc="sum").fillna(0)[ORDER]
        t = t.loc[t.sum(axis=1).sort_values().index]
        t.plot.barh(stacked=True, ax=ax, color=[COLORS[i] for i in ORDER])
        ax.set_title(title)
        ax.set_ylabel("")
        ax.set_xlabel("Order value")
        save(fig, name)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    g = segment(df, "Category").sort_values("Cancel %")
    lo, hi = zip(*[map(float, s.split("-")) for s in g["Cancel 95% CI"]])
    ax.errorbar(g["Cancel %"], g.index, xerr=[g["Cancel %"] - lo, hi - g["Cancel %"]], fmt="o", color=NAVY, capsize=3)
    ax.axvline(100 * (df["Status"] == "Cancelled").mean(), ls="--", color="grey")
    ax.set_title("Do cancellation rates really differ by category?")
    ax.set_xlabel("Cancelled orders, % (95% interval; dashed = overall)")
    save(fig, "04_cancel_rate_intervals")

    fig, ax = plt.subplots(figsize=(9, 4))
    days = pd.date_range(df["Date"].min(), df["Date"].max())
    daily = df.groupby("Date").size().reindex(days, fill_value=0)
    ax.plot(daily.index, daily.values, color="#B8C2CC", label="Daily orders")
    ax.plot(daily.index, daily.rolling(7).mean(), color=NAVY, lw=2.2, label="7-day average")
    ax.set_title("Is order volume changing over the period?")
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d %b"))
    ax.legend(frameon=False)
    save(fig, "05_daily_orders")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(df["Total Sales"], bins=range(0, 6251, 250), color=NAVY)
    ax.axvline(df["Total Sales"].median(), color="#E8A33D", label="Median")
    ax.axvline(df["Total Sales"].mean(), color="#C2483D", label="Mean")
    ax.set_title("How skewed are order values?")
    ax.set_xlabel("Order value")
    ax.set_ylabel("Orders")
    ax.legend(frameon=False)
    save(fig, "06_order_value_distribution")
    return out


if __name__ == "__main__":
    matplotlib.use("Agg")
    df = load()
    FIG.mkdir(parents=True, exist_ok=True)
    for k, v in kpis(df).items():
        print(f"{k}: {v}")
    for c in ["Category", "Product", "Customer Location", "Payment Method", "Month"]:
        print("\n", segment(df, c).to_string())
    print("\n", independence_tests(df).to_string(index=False))
    figures(df)
