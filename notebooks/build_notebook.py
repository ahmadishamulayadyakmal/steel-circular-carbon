"""Regenerate notebooks/01_circular_carbon.ipynb with nbformat.

Run from the repo root:  python notebooks/build_notebook.py
Then execute:  .venv/bin/jupyter nbconvert --to notebook --execute
    notebooks/01_circular_carbon.ipynb --output 01_circular_carbon.ipynb
    --allow-errors=False --ExecutePreprocessor.timeout=300
"""
import pathlib

import nbformat as nbf

ROOT = pathlib.Path(__file__).resolve().parent.parent
NB = ROOT / "notebooks" / "01_circular_carbon.ipynb"

nb = nbf.v4.new_notebook()
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
               "language_info": {"name": "python", "version": "3.12.3"}}
cells = []


def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))


def code(text):
    cells.append(nbf.v4.new_code_cell(text))


md("# Steel Circular Carbon: Scrap, EAF, and the Carbon Cost of a Tonne of Steel\n"
   "\n"
   "Business question: how much carbon does the steel route decide, and how "
   "much scrap do China and Indonesia actually have to run the cleaner route?\n"
   "\n"
   "Sources: World Steel Association, BIR, IRENA, Global Energy Monitor — "
   "see `data/SOURCES.md`. Scenario figures are illustrative calculations, "
   "not forecasts.")

code("import pathlib\n"
     "import pandas as pd\n"
     "import matplotlib.pyplot as plt\n"
     "\n"
     "ROOT = pathlib.Path.cwd()\n"
     "if not (ROOT / 'data').exists():\n"
     "    ROOT = ROOT.parent\n"
     "DATA = ROOT / 'data'\n"
     "OUT = ROOT / 'outputs'\n"
     "OUT.mkdir(exist_ok=True)\n"
     "\n"
     "intensity = pd.read_csv(DATA / 'route_intensity.csv')\n"
     "routes = pd.read_csv(DATA / 'country_routes.csv')\n"
     "prod = pd.read_csv(DATA / 'production.csv')\n"
     "recycled = pd.read_csv(DATA / 'recycled_use.csv')\n"
     "share = pd.read_csv(DATA / 'recycled_share.csv')\n"
     "scen = pd.read_csv(DATA / 'scenarios.csv')\n"
     "ind = pd.read_csv(DATA / 'indonesia.csv')\n"
     "print('tables loaded:', {n: len(d) for n, d in [\n"
     "    ('intensity', intensity), ('routes', routes), ('production', prod),\n"
     "    ('recycled', recycled), ('share', share), ('scenarios', scen), ('indonesia', ind)]})")

md("## 1. The route is the carbon decision\n"
   "\n"
   "Worldsteel 2024 intensities (scope 1+2+3): BF-BOF 2.34, DRI-EAF 1.47, "
   "scrap-EAF 0.69 t CO2 per tonne of crude steel.")

code("fig, ax = plt.subplots(figsize=(7, 4))\n"
     "sub = intensity[intensity['route'] != 'World average']\n"
     "ax.bar(sub['route'], sub['co2_t_per_t_crude_steel'])\n"
     "ax.set_ylabel('t CO2 / t crude steel (2024)')\n"
     "ax.set_title('CO2 intensity by production route')\n"
     "for i, v in enumerate(sub['co2_t_per_t_crude_steel']):\n"
     "    ax.text(i, v + 0.05, f'{v:.2f}', ha='center')\n"
     "fig.tight_layout(); fig.savefig(OUT / 'route_intensity.png', dpi=120); plt.show()\n"
     "bf, eaf = 2.34, 0.69\n"
     "print(f'Scrap-EAF is {(bf - eaf) / bf * 100:.1f}% below BF-BOF per tonne')\n"
     "print(f'Every tonne of scrap avoids 1.5 t CO2; 630 Mt/yr recycled -> ~{630 * 1.5:.0f} Mt CO2/yr avoided')")

md("## 2. Who runs EAFs — and who recycles\n"
   "\n"
   "EAF share of crude steel in 2025 (worldsteel) against the recycled "
   "share of production (BIR 2023, except China/Turkey 2025). The two "
   "track together: EAFs need scrap.")

code("r25 = routes[routes['year'] == 2025].set_index('country')\n"
     "s23 = share[share['year'] == 2023].set_index('country')['recycled_share_pct']\n"
     "both = r25[['eaf_pct']].join(s23.rename('recycled_share_pct'), how='inner')\n"
     "print(both)\n"
     "fig, ax = plt.subplots(figsize=(7, 4))\n"
     "both.plot.bar(ax=ax)\n"
     "ax.set_ylabel('% of crude steel production')\n"
     "ax.set_title('EAF share vs recycled-steel share (2025 EAF, 2023 recycled share)')\n"
     "fig.tight_layout(); fig.savefig(OUT / 'eaf_vs_recycled.png', dpi=120); plt.show()")

md("## 3. China: the scrap bottleneck\n"
   "\n"
   "China's recycled steel use grew from 90 Mt (2016) to 227 Mt (2025), "
   "yet that is only 23.6% of its 960.8 Mt of crude output — because "
   "output grew faster than the scrap pool. In H1 2026 use fell 7.1% "
   "year on year to 101.32 Mt (BIR) — a partial-year figure, plotted "
   "separately below, not as a full-year point.")

code("china = recycled[recycled['entity'] == 'China'].copy()\n"
     "print(china[['year', 'recycled_steel_use_mt', 'recycled_share_pct', 'value_type']].to_string(index=False))\n"
     "fig, ax = plt.subplots(figsize=(7, 4))\n"
     "rep = china[china['value_type'] == 'reported']\n"
     "ax.plot(rep['year'], rep['recycled_steel_use_mt'], marker='o', label='reported (full-year)')\n"
     "proj = china[china['value_type'] == 'projection']\n"
     "ax.plot(proj['year'], proj['recycled_steel_use_mt'], marker='x', linestyle='--', label='projection')\n"
     "h1 = china[china['value_type'].str.contains('H1', na=False)]\n"
     "ax.plot(h1['year'], h1['recycled_steel_use_mt'], marker='s', linestyle='None', label='H1 2026 (partial-year)')\n"
     "ax.set_ylabel('Recycled steel use (Mt)')\n"
     "ax.set_title('China recycled steel use')\n"
     "ax.legend(); fig.tight_layout(); fig.savefig(OUT / 'china_scrap.png', dpi=120); plt.show()\n"
     "print('Growth 2016-2025: %.0f%%' % ((227 - 90) / 90 * 100))")

md("## 4. Indonesia: capacity exists, expansion does not\n"
   "\n"
   "Production is ~80% BF-BOF / ~20% EAF (AEER 2025), but 42.5% of "
   "capacity is EAF while only 5.4% of planned expansion is EAF (GEM).")

code("print(ind[['indicator', 'value', 'unit', 'year']].to_string(index=False))\n"
     "fig, ax = plt.subplots(figsize=(7, 4))\n"
     "ax.plot(prod['year'], prod['indonesia_mt'], marker='o')\n"
     "ax.set_ylabel('Crude steel (Mt)')\n"
     "ax.set_title('Indonesia crude steel production, 2015-2025')\n"
     "fig.tight_layout(); fig.savefig(OUT / 'indonesia_production.png', dpi=120); plt.show()\n"
     "print('Indonesia output 2015-2025: %.1f -> %.1f Mt (%.0f%% growth)' % (\n"
     "    prod['indonesia_mt'].iloc[0], prod['indonesia_mt'].iloc[-1],\n"
     "    (prod['indonesia_mt'].iloc[-1] / prod['indonesia_mt'].iloc[0] - 1) * 100))")

md("## 5. Illustrative scenarios: closing the EAF gap\n"
   "\n"
   "Arithmetic, not forecasts — constant crude output, non-EAF share "
   "treated as BF-BOF (2.34 t CO2/t), scrap-EAF at 0.69 t CO2/t.")

code("print(scen[['scope', 'scenario_label', 'scenario_eaf_pct',\n"
     "            'scenario_avg_co2_intensity_t_per_t', 'co2_saving_vs_baseline_mt']].to_string(index=False))\n"
     "fig, ax = plt.subplots(figsize=(8, 4))\n"
     "ax.barh(scen['scenario_label'], scen['co2_saving_vs_baseline_mt'])\n"
     "ax.set_xlabel('CO2 saved vs today (Mt/yr)')\n"
     "ax.set_title('Illustrative EAF-share scenarios')\n"
     "fig.tight_layout(); fig.savefig(OUT / 'scenarios.png', dpi=120); plt.show()\n"
     "\n"
     "# independent recomputation of the headline scenario\n"
     "saving = (20.0 - 10.6) / 100 * 960.8 * (2.34 - 0.69)\n"
     "assert abs(saving - 149.0) < 0.5, saving\n"
     "print(f'China EAF 10.6% -> 20% saves {saving:.1f} Mt CO2/yr')")

nb["cells"] = cells
nbf.write(nb, NB)
print(f"Wrote {NB} with {len(cells)} cells")
