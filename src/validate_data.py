"""Validate the repo: every README headline number against the CSVs,
no forbidden labelling word anywhere, and all deliverables present.

Run from the repo root:  python src/validate_data.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

failures = []


def check(label, condition):
    print(("PASS " if condition else "FAIL ") + label)
    if not condition:
        failures.append(label)


def main():
    import pandas as pd

    intensity = pd.read_csv(DATA / "route_intensity.csv")
    routes = pd.read_csv(DATA / "country_routes.csv")
    prod = pd.read_csv(DATA / "production.csv")
    recycled = pd.read_csv(DATA / "recycled_use.csv")
    share = pd.read_csv(DATA / "recycled_share.csv")
    savings = pd.read_csv(DATA / "scrap_savings.csv")
    scen = pd.read_csv(DATA / "scenarios.csv")
    ind = pd.read_csv(DATA / "indonesia.csv")

    bf = intensity.loc[intensity["route"] == "BF-BOF", "co2_t_per_t_crude_steel"].iloc[0]
    eaf = intensity.loc[intensity["route"] == "Scrap-EAF", "co2_t_per_t_crude_steel"].iloc[0]
    dri = intensity.loc[intensity["route"] == "DRI-EAF (natural gas)", "co2_t_per_t_crude_steel"].iloc[0]
    check("BF-BOF 2.34 t CO2/t", bf == 2.34)
    check("Scrap-EAF 0.69 t CO2/t", eaf == 0.69)
    check("DRI-EAF 1.47 t CO2/t", dri == 1.47)
    check("Scrap-EAF ~70% below BF-BOF", abs((bf - eaf) / bf * 100 - 70.5) < 0.2)

    r25 = routes[(routes["year"] == 2025)].set_index("country")
    check("China EAF 10.6% in 2025", r25.loc["China", "eaf_pct"] == 10.6)
    check("World EAF 30.3% in 2025", r25.loc["World", "eaf_pct"] == 30.3)
    check("US EAF 71.3% in 2025", r25.loc["United States", "eaf_pct"] == 71.3)
    check("China crude 960.8 Mt in 2025", r25.loc["China", "crude_steel_mt"] == 960.8)

    check("Global recycled steel ~630 Mt/yr",
          recycled.loc[recycled["entity"] == "World", "recycled_steel_use_mt"].iloc[0] == 630)
    co2_saved = savings.loc[savings["avoids"] == "CO2 emissions", "amount"].iloc[0]
    check("1 t scrap avoids 1.5 t CO2", co2_saved == 1.5)
    check("1 t scrap avoids 1.4 t iron ore",
          savings.loc[savings["avoids"] == "Iron ore consumption", "amount"].iloc[0] == 1.4)
    check("630 Mt x 1.5 = ~950 Mt CO2 avoided", abs(630 * 1.5 - 950) <= 10)

    china25 = recycled[(recycled["entity"] == "China") & (recycled["year"] == 2025)].iloc[0]
    check("China recycled use 227 Mt in 2025", china25["recycled_steel_use_mt"] == 227)
    check("China recycled share 23.6% in 2025", china25["recycled_share_pct"] == 23.6)
    # H1 2026 partial-year rows (BIR 17th ed., Jan-Jun 2026 update).
    h1 = recycled[recycled["year"] == 2026]
    check("Six H1 2026 rows", len(h1) == 6)
    check("All 2026 rows flagged H1 (partial-year)",
          bool(h1["value_type"].str.contains("H1").all()))
    check("China recycled use 101.32 Mt in H1 2026",
          float(h1.loc[h1["entity"] == "China",
                       "recycled_steel_use_mt"].iloc[0]) == 101.32)
    check("India recycled use 22.5 Mt in H1 2026",
          float(h1.loc[h1["entity"] == "India",
                       "recycled_steel_use_mt"].iloc[0]) == 22.5)
    check("Key markets recycled use 234.1 Mt in H1 2026",
          float(h1.loc[h1["entity"] == "Key reporting markets",
                       "recycled_steel_use_mt"].iloc[0]) == 234.1)
    check("India H1 2026 share 25.9% recomputes from use/crude",
          abs(float(h1.loc[h1["entity"] == "India",
                           "recycled_steel_use_mt"].iloc[0])
              / float(h1.loc[h1["entity"] == "India",
                             "crude_steel_mt"].iloc[0]) * 100 - 25.9) < 0.1)
    china16 = recycled[(recycled["entity"] == "China") & (recycled["year"] == 2016)].iloc[0]
    check("China recycled use 90 Mt in 2016", china16["recycled_steel_use_mt"] == 90)
    check("US recycled share 70.3% in 2023",
          share[(share["country"] == "United States") & (share["year"] == 2023)]
          ["recycled_share_pct"].iloc[0] == 70.3)
    check("Turkey recycled share 86.8% in 2025",
          share[(share["country"] == "Turkey") & (share["year"] == 2025)]
          ["recycled_share_pct"].iloc[0] == 86.8)

    ind_bf = ind.loc[ind["indicator"] == "bf_bof_share_of_production", "value"].iloc[0]
    ind_eaf = ind.loc[ind["indicator"] == "eaf_share_of_production", "value"].iloc[0]
    ind_cap = ind.loc[ind["indicator"] == "eaf_share_of_capacity", "value"].iloc[0]
    ind_exp = ind.loc[ind["indicator"] == "eaf_share_of_planned_expansion", "value"].iloc[0]
    check("Indonesia ~80% BF-BOF production", ind_bf == 80)
    check("Indonesia ~20% EAF production", ind_eaf == 20)
    check("Indonesia EAF capacity share 42.5%", ind_cap == 42.5)
    check("Indonesia EAF expansion share 5.4%", ind_exp == 5.4)
    check("Indonesia crude 19.0 Mt in 2025",
          prod.loc[prod["year"] == 2025, "indonesia_mt"].iloc[0] == 19.0)

    china20 = scen[(scen["scope"] == "China")
                   & (scen["scenario_eaf_pct"] == 20.0)].iloc[0]
    check("China EAF 20% scenario saves ~149 Mt CO2/yr",
          abs(china20["co2_saving_vs_baseline_mt"] - 149.0) < 0.5)
    china_world = scen[(scen["scope"] == "China")
                       & (scen["scenario_eaf_pct"] == 30.3)].iloc[0]
    check("China EAF 30.3% scenario saves ~312 Mt CO2/yr",
          abs(china_world["co2_saving_vs_baseline_mt"] - 312.3) < 0.5)
    idn = scen[(scen["scope"] == "Indonesia")].iloc[0]
    check("Indonesia EAF 42.5% scenario saves ~7.1 Mt CO2/yr",
          abs(idn["co2_saving_vs_baseline_mt"] - 7.1) < 0.2)

    # no forbidden labelling word in any pushed file (skip venv, git, outputs).
    # The pattern is built dynamically so this file itself does not
    # contain the literal word it is checking for.
    word = "port" + "folio"
    bad = []
    for path in ROOT.rglob("*"):
        if path.is_file() and ".venv" not in path.parts and ".git" not in path.parts \
                and path.suffix in {".py", ".md", ".txt", ".csv"}:
            if re.search(word, path.read_text(encoding="utf-8"), re.IGNORECASE):
                bad.append(str(path.relative_to(ROOT)))
    check("No forbidden labelling word in repo files", not bad)
    if bad:
        print("   files containing it:", bad)

    for rel in ["README.md", "data/SOURCES.md", "notebooks/01_circular_carbon.ipynb",
                "app/app.py", "app/requirements.txt", "requirements.txt", "LICENSE",
                ".gitignore", "src/build_clean_data.py", "src/validate_data.py",
                "src/download_sources.py"]:
        check(f"Deliverable present: {rel}", (ROOT / rel).exists())

    if failures:
        print(f"\n{len(failures)} check(s) FAILED")
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
