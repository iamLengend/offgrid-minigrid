from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]

# Load hourly PV data from Sept 1

df = pd.read_csv(ROOT / "data/processed/pv_profile.csv" , index_col=0, parse_dates=True)
print(df.head())

monthly = df["pv_cf"].groupby(df.index.month).mean()
print(monthly.round(3))

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(months, monthly.values, color="orange", alpha=0.7)
ax.axhline (df["pv_cf"].mean(), color="black", linestyle="--", label="Annual Average")
ax.set_ylabel("Capacity Factor [-]")
ax.set_title("Kavaratti: Monthly Average PV Capacity Factor (2019)")
ax.legend()
fig.tight_layout()
plt.show()

out = ROOT / "result/pv_monthly_cf.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=150)
print(f"Saved figure to {out}")