"""Plot the US yield curve (10-year minus 2-year Treasury) against recessions.

The data comes from FRED, run by the Federal Reserve Bank of St. Louis.
No API key is needed.
"""
import matplotlib.pyplot as plt
import pandas as pd

START_DATE = "2000-01-01"
OUTPUT = "yield_curve.png"
FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}&cosd={start}"


def load(series):
    """Download one FRED series as a dated column of numbers."""
    data = pd.read_csv(
        FRED_CSV.format(series=series, start=START_DATE), index_col=0, parse_dates=True
    )
    return pd.to_numeric(data[series], errors="coerce").dropna()


spread = load("T10Y2Y")     # daily: 10-year yield minus 2-year yield
recession = load("USREC")   # monthly: 1 during a recession, 0 otherwise

# USREC has one value per month, dated the 1st. Give every trading day the
# value of its own month. Months FRED has not published yet stay empty.
recession.index = recession.index.to_period("M")
in_recession = recession.reindex(spread.index.to_period("M")).to_numpy() == 1

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(spread.index, spread, color="#1d4ed8", linewidth=1.3, label="10-year minus 2-year yield")
ax.axhline(0, color="#b91c1c", linestyle="--", linewidth=1, label="Zero line")
ax.fill_between(spread.index, 0, 1, where=in_recession, transform=ax.get_xaxis_transform(),
                color="grey", alpha=0.3, label="Recession (NBER)")
ax.fill_between(spread.index, spread, 0, where=spread < 0, color="#b91c1c", alpha=0.35,
                label="Inverted (below zero)")
ax.set_title("US yield curve and recessions since 2000")
ax.set_ylabel("Difference in yield (percentage points)")
ax.grid(True, linestyle=":", linewidth=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(OUTPUT, dpi=110)

print(f"{len(spread):,} trading days, {spread.index[0]:%d %b %Y} to {spread.index[-1]:%d %b %Y}")
print(f"Days below zero: {(spread < 0).sum():,}")
print(f"Chart saved to {OUTPUT}")
plt.show()
