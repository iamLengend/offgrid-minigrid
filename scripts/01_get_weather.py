"""
Step 1 - Download hourly weather and PV output for the site from PVGIS.

Output: data/processed/pv_profile.csv with columns
    pv_cf        PV capacity factor (0..1) = output per kW installed
    poa_global   irradiance on the tilted panel [W/m2]
    temp_air     air temperature at 2 m [degC]
    wind_speed   wind speed at 10 m [m/s]

Run from the repo root:
    python scripts/01_get_weather.py
"""

from pathlib import Path

import pandas as pd
import yaml
from pvlib.iotools import get_pvgis_hourly

ROOT = Path(__file__).resolve().parents[1]
cfg = yaml.safe_load(open(ROOT / "config.yaml"))
site, w, paths = cfg["site"], cfg["weather"], cfg["paths"]

PEAK_KW = 1.0  # simulate 1 kWp, so output in kW == capacity factor

print(f"Downloading PVGIS data for {site['name']} ({site['lat']}, {site['lon']}) ...")
result = get_pvgis_hourly(
    latitude=site["lat"],
    longitude=site["lon"],
    start=w["start_year"],
    end=w["end_year"],
    raddatabase=w["source"],
    components=False,          # we only need total irradiance, not its parts
    surface_tilt=w["pv_tilt"],
    surface_azimuth=w["pv_azimuth"],
    pvcalculation=True,        # let PVGIS compute PV output incl. temperature losses
    peakpower=PEAK_KW,
    loss=w["pv_system_loss"],
)
data = result[0]  # pvlib returns (data, metadata)

# Save the untouched download first, so you can always trace back to the source
raw_dir = ROOT / paths["raw"]
raw_dir.mkdir(parents=True, exist_ok=True)
data.to_csv(raw_dir / "pvgis_raw.csv")

# PVGIS gives PV power 'P' in W for our 1 kWp system -> divide by 1000 W
profile = pd.DataFrame(index=data.index)
profile["pv_cf"] = (data["P"] / (PEAK_KW * 1000)).clip(0, 1)
profile["poa_global"] = data["poa_global"]
profile["temp_air"] = data["temp_air"]
profile["wind_speed"] = data["wind_speed"]

# PVGIS timestamps are at hh:10 or similar (UTC) -> round to the full hour
profile.index = profile.index.floor("h")
profile.index.name = "time_utc"

out_dir = ROOT / paths["processed"]
out_dir.mkdir(parents=True, exist_ok=True)
profile.to_csv(out_dir / "pv_profile.csv")

# Quick sanity check - look at these numbers before moving on!
print(f"Hours: {len(profile)}")
print(f"Mean PV capacity factor: {profile['pv_cf'].mean():.3f}")
print(f"Annual yield: {profile['pv_cf'].sum():.0f} kWh per kWp")
print(f"Mean air temperature: {profile['temp_air'].mean():.1f} degC")
print(f"Saved to {out_dir / 'pv_profile.csv'}")
