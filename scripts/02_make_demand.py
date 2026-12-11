from pathlib import Path
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
cfg = yaml.safe_load(open(ROOT / "config.yaml"))
d = cfg["demand"]

weather = pd.read_csv(ROOT / "data/processed/pv_profile.csv", index_col=0, parse_dates=True)
temp = weather["temp_air"].values
# assumption of a typical day
#                 0h    1h    2h    3h    4h    5h    6h    7h    8h    9h   10h   11h
daily_shape = [0.40, 0.40, 0.40, 0.44, 0.44, 0.54, 0.55, 0.70, 0.70, 0.73, 0.70, 0.70,
               0.7, 0.7, 0.7, 0.74, 0.75, 0.72, 1.00, 1.00, 1.00, 0.90, 1.00, 0.70]
#                12h   13h   14h   15h   16h   17h   18h   19h   20h   21h   22h   23h

local_hour = weather.index.tz_convert(d["timezone"]).hour
shape = np.array(daily_shape)[local_hour]

# temperature effect and then scale to to annaual total

temp_factor = 1 + d["temp_sensitivity"] * (temp - temp.mean())
load = shape * temp_factor
load = load / load.sum() * d["annual_mwh"]

# save to file
demand = pd.DataFrame({"load_mw": load}, index=weather.index)
out = ROOT / "data/processed/demand.csv"
demand.to_csv(out)

print(f"Annual demand: {demand['load_mw'].sum():.0f} MWh")
print(f"Peak load:     {demand['load_mw'].max():.2f} MW")
print(f"Mean load:     {demand['load_mw'].mean():.2f} MW")
print(f"Load factor:   {demand['load_mw'].mean() / demand['load_mw'].max():.2f}")
print(f"Saved to {out}")