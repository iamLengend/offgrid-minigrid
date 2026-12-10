# Off-grid PV–battery–hydrogen mini-grid under climate change

**Question:** What is the least-cost renewable off-grid power system for a remote community today,
and how does the optimal design (and cost) change under projected future climate?

**Site:** Kavaratti, Lakshadweep (India), an isolated island grid with no connection to the mainland.
Lakshadweep's power has historically come almost entirely from imported diesel. In 2024 Kavaratti got
its first grid-connected solar plant (1.7 MW PV across Kavaratti and Agatti, 1.4 MWh battery). This project asks how far
that could go: what would a fully renewable system cost, and is it robust to a changing climate?

> 🚧 Work in progress. Sections marked TODO get filled in as the project develops.

## Approach
1. **Weather & PV**: hourly PV output from PVGIS (ERA5), `scripts/01_get_weather.py`
2. **Demand**: stochastic household/community load profile with RAMP, TODO
3. **Model**: single-node capacity expansion in PyPSA (PV, battery, electrolyser + H₂ storage + fuel cell, diesel backup), solved with HiGHS, TODO
4. **Climate scenarios**: perturb weather with projected changes (temperature, irradiance), TODO
5. **Results**: system cost (LCOE), capacity mix, storage dispatch, sensitivity, TODO

## Results
TODO: key figure + 3-bullet summary

## Run it yourself
```bash
conda env create -f environment.yml
conda activate offgrid
python scripts/01_get_weather.py
```

## Repository structure
```
config.yaml          all settings (site, costs, scenarios)
scripts/             numbered pipeline steps
data/raw/            untouched downloads (git-ignored)
data/processed/      cleaned inputs (git-ignored)
results/             figures and tables
notebooks/           exploration
```

## Data sources
- PVGIS, European Commission JRC: hourly PV and weather data
- TODO: cost assumptions source (e.g. Danish Energy Agency technology catalogue)

## Author
Adithyan Shaji, M.Sc. Process, Energy and Environmental Systems Engineering, TU Berlin
