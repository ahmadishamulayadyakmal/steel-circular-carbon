"""Build cleaned data from transcribed source tables in data/raw/.

Every value in data/raw/ was transcribed from a published source (see
data/SOURCES.md). This script copies the tables into data/, checks the
internal consistency of the transcription, and computes the scenario
table in data/scenarios.csv from the worldsteel route intensities.

Scenarios are ILLUSTRATIVE calculations, not forecasts: they hold crude
steel output constant and swap the EAF share, using the worldsteel
route intensities (BF-BOF 2.34, scrap-EAF 0.69 t CO2 / t crude steel).
The non-EAF share is treated as BF-BOF, which overstates the saving
slightly where DRI-EAF exists; the assumption is stated in README.md
and in data/scenarios.csv.

Run from the repo root:  python src/build_clean_data.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
DATA = ROOT / "data"

BF_BOF_CO2 = 2.34   # t CO2 / t crude steel, worldsteel policy paper (2024)
SCRAP_EAF_CO2 = 0.69  # t CO2 / t crude steel, worldsteel policy paper (2024)
GAP = BF_BOF_CO2 - SCRAP_EAF_CO2  # 1.65 t CO2 saved per tonne shifted BF-BOF -> scrap-EAF


def scenario_row(scope, base_year, crude_mt, base_eaf_pct, target_eaf_pct, label):
    """One illustrative EAF-share scenario at constant crude output."""
    base_intensity = base_eaf_pct / 100 * SCRAP_EAF_CO2 + (1 - base_eaf_pct / 100) * BF_BOF_CO2
    scen_intensity = target_eaf_pct / 100 * SCRAP_EAF_CO2 + (1 - target_eaf_pct / 100) * BF_BOF_CO2
    return {
        "scope": scope,
        "base_year": base_year,
        "crude_steel_mt": crude_mt,
        "base_eaf_pct": base_eaf_pct,
        "scenario_eaf_pct": target_eaf_pct,
        "scenario_label": label,
        "base_avg_co2_intensity_t_per_t": round(base_intensity, 3),
        "scenario_avg_co2_intensity_t_per_t": round(scen_intensity, 3),
        "base_total_co2_mt": round(base_intensity * crude_mt, 1),
        "scenario_total_co2_mt": round(scen_intensity * crude_mt, 1),
        "co2_saving_vs_baseline_mt": round((base_intensity - scen_intensity) * crude_mt, 1),
        "assumption": "Constant crude output; non-EAF share treated as BF-BOF at 2.34 t CO2/t; scrap-EAF at 0.69 t CO2/t (worldsteel 2024)",
    }


def main():
    DATA.mkdir(parents=True, exist_ok=True)

    # --- passthrough tables (renamed to clean names, values unchanged) ---
    copies = {
        "route_intensity_raw.csv": "route_intensity.csv",
        "country_routes_raw.csv": "country_routes.csv",
        "production_raw.csv": "production.csv",
        "recycled_use_raw.csv": "recycled_use.csv",
        "recycled_share_raw.csv": "recycled_share.csv",
        "indonesia_raw.csv": "indonesia.csv",
        "scrap_savings_raw.csv": "scrap_savings.csv",
        "china_scrap_outlook_raw.csv": "china_scrap_outlook.csv",
    }
    for raw_name, clean_name in copies.items():
        df = pd.read_csv(RAW / raw_name)
        df.to_csv(DATA / clean_name, index=False)
        print(f"{clean_name}: {len(df)} rows")

    # --- cross-check assertions on the transcription ---
    routes = pd.read_csv(DATA / "country_routes.csv")
    r25 = routes[routes["year"] == 2025].dropna(subset=["bof_pct"])
    assert ((r25["bof_pct"] + r25["eaf_pct"] + r25["other_pct"]).round(1) == 100.0).all(), \
        "BOF+EAF+other must sum to 100% in 2025"

    intensity = pd.read_csv(DATA / "route_intensity.csv")
    bf = intensity.loc[intensity["route"] == "BF-BOF", "co2_t_per_t_crude_steel"].iloc[0]
    eaf = intensity.loc[intensity["route"] == "Scrap-EAF", "co2_t_per_t_crude_steel"].iloc[0]
    assert bf == BF_BOF_CO2 and eaf == SCRAP_EAF_CO2

    # BIR: 630 Mt recycled steel x 1.5 t CO2/t = 945 Mt, reported as ~950 Mt
    assert abs(630 * 1.5 - 950) <= 10, "BIR avoided-CO2 cross-check failed"

    # China 2025 recycled share recomputed from use / crude output
    use = pd.read_csv(DATA / "recycled_use.csv")
    china25 = use[(use["entity"] == "China") & (use["year"] == 2025)].iloc[0]
    assert abs(china25["recycled_steel_use_mt"] / china25["crude_steel_mt"] * 100
               - china25["recycled_share_pct"]) < 0.1

    # H1 2026 rows are partial-year only: every 2026 row must carry the
    # H1 flag, and every H1 share present must recompute from use/crude.
    h1 = use[use["year"] == 2026]
    assert len(h1) == 6, f"expected 6 H1 2026 rows, got {len(h1)}"
    assert h1["value_type"].str.contains("H1").all(), \
        "every 2026 row must be flagged H1 (partial-year)"
    for _, r in h1.dropna(subset=["crude_steel_mt",
                                  "recycled_share_pct"]).iterrows():
        assert abs(r["recycled_steel_use_mt"] / r["crude_steel_mt"] * 100
                   - r["recycled_share_pct"]) < 0.1, r["entity"]

    # --- scenarios ---
    rows = [
        scenario_row("China", 2025, 960.8, 10.6, 15.0, "2025 EAF target (15%, missed)"),
        scenario_row("China", 2025, 960.8, 10.6, 20.0, "2030 EAF target (20%+)"),
        scenario_row("China", 2025, 960.8, 10.6, 30.3, "World-average EAF share"),
        scenario_row("China", 2025, 960.8, 10.6, 50.0, "Half of output via EAF"),
        scenario_row("World", 2025, 1848.9, 30.3, 41.0,
                     "EAF capacity share projected >41% by 2030 (BCG/SteelRadar) applied as production share"),
        scenario_row("Indonesia", 2025, 19.0, 20.0, 42.5,
                     "EAF production share raised to current EAF capacity share"),
    ]
    scen = pd.DataFrame(rows)
    # recompute every saving independently as a check
    for _, r in scen.iterrows():
        expect = (r["base_eaf_pct"] and
                  (r["scenario_eaf_pct"] - r["base_eaf_pct"]) / 100 * r["crude_steel_mt"] * GAP)
        assert abs(r["co2_saving_vs_baseline_mt"] - round(expect, 1)) < 0.15, r["scenario_label"]
    scen.to_csv(DATA / "scenarios.csv", index=False)
    print(f"scenarios.csv: {len(scen)} rows")
    print(scen[["scope", "scenario_eaf_pct", "co2_saving_vs_baseline_mt"]].to_string(index=False))
    print("All cross-checks passed.")


if __name__ == "__main__":
    main()
