Moved to https://github.com/ahmadishamulayadyakmal/steel-market-china-indonesia/tree/main/carbon

# Steel Circular Carbon: Scrap, EAF, and the Carbon Cost of a Tonne of Steel

How much carbon does the steel route decide — and how much scrap do
China and Indonesia actually have to run the cleaner route?

Short answer: the route decides most of it. A tonne of steel from a
blast furnace emits **2.34 t of CO2**; the same tonne from scrap in an
electric arc furnace emits **0.69 t** — about 70% less. Every tonne of
scrap used avoids **1.5 t of CO2**. But scrap is the constraint: China
runs only 10.6% of its steel through EAFs, and Indonesia's steel is
still ~80% blast-furnace based, while its new capacity is almost all
blast-furnace too.

All numbers below come from the World Steel Association, the Bureau of
International Recycling (BIR), the IEA/IRENA, and the Global Energy
Monitor. Full citations, per-file notes, and revision flags are in
[`data/SOURCES.md`](data/SOURCES.md). Scenario figures are derived
calculations, labelled as such — not forecasts and not observed data.

## Key findings

### 1. The route is the carbon decision

| Route | CO2 (t/t crude steel) | GHG (t/t) | Energy (GJ/t) |
|---|---:|---:|---:|
| BF-BOF | 2.34 | 2.66 | 24.2 |
| DRI-EAF (natural gas) | 1.47 | 1.66 | 23.13 |
| Scrap-EAF | 0.69 | 0.71 | — |
| World average (2024) | 1.92 | 2.18 | 20.95 |

Source: worldsteel policy paper "Climate change and the production of
iron and steel" (2024 data, scope 1+2+3); energy: IRENA 2023 citing
WSA. Scrap-EAF energy is not in the same vintage — the IEA notes
scrap-based production needs about one-eighth the energy of ore-based
production, so no GJ/t figure is invented here.

### 2. Recycling already avoids ~950 Mt of CO2 a year

About **630 Mt of recycled steel** is used each year in global steel
production (BIR/worldsteel), preventing **almost 950 Mt of CO2**
emissions — 630 × 1.5 t CO2 per tonne of scrap. The same tonne of scrap
also avoids 1.4 t of iron ore, 740 kg of coal and 120 kg of limestone.

But the recycled share of production is very uneven (BIR): Turkey
86.8% and the USA 70.3% of crude output, the EU-27 58.2%, Japan 36.8%
— against **China 23.6%** in 2025. The countries that make the most
steel recycle the smallest share of it.

### 3. China: the world's biggest steelmaker is the scrap bottleneck

- China made **960.8 Mt of crude steel in 2025 (52.0% of world
  output)** but only **10.6%** of it in EAFs, against 30.3% globally
  and 71.3% in the USA — missing its own 15% EAF target for 2025.
  The 2030 target is 20%+.
- China is still the world's largest scrap user in absolute terms:
  recycled steel use rose from **90 Mt in 2016** to **220 Mt in
  2020** and **227 Mt in 2025**. The 2024 figure in the data
  (236.42 Mt) is an analyst projection, flagged as such. The first
  half of 2026 kept the pattern: China's recycled use fell 7.1%
  year on year to **101.32 Mt in H1 2026** (BIR), while India's
  surged 17% to 22.5 Mt and the US rose 9.3% to 29.4 Mt. H1 figures
  are partial-year and flagged as such in the data — they are not
  full-year totals.
- Why so little EAF? China built most of its steel-using stock
  recently, so end-of-life scrap is still limited — steel lasts
  decades in buildings and vehicles, so today's scrap reflects what
  was built decades ago. Modelled outlooks put China's scrap use at
  397 Mt by 2050 (business as usual) or 487 Mt (net zero), cutting
  383–657 Mt CO2/yr versus 2020 (Global Efficiency Intelligence).

### 4. Indonesia: EAF capacity exists, expansion does not

- Indonesia made **19.0 Mt of crude steel in 2025** (worldsteel
  estimate), up from 4.9 Mt in 2015. About **80% of production is
  BF-BOF and ~20% EAF** (AEER, 2025).
- The twist is in capacity, not production: **42.5% of Indonesia's
  current capacity is EAF, but only 5.4% of its planned expansion
  uses EAF** (Global Energy Monitor). Across India, Indonesia,
  Malaysia and Vietnam, 466 Mtpa of new capacity is planned and only
  12.8% of it is EAF — a carbon lock-in risk.
- AEER estimates Indonesian output could grow **twelvefold by 2060**,
  with emissions rising 11.7x from 2023 if coal-based production
  continues.

### 5. What closing the EAF gap would save (illustrative scenarios)

Holding crude output constant and swapping EAF share, using the
worldsteel intensities (BF-BOF 2.34, scrap-EAF 0.69 t CO2/t):

| Scenario | EAF share | CO2 saved vs today |
|---|---:|---:|
| China → 15% (missed 2025 target) | 10.6% → 15% | ~70 Mt/yr |
| China → 20% (2030 target) | 10.6% → 20% | **~149 Mt/yr** |
| China → world average 30.3% | 10.6% → 30.3% | ~312 Mt/yr |
| World → 41% EAF | 30.3% → 41% | ~326 Mt/yr |
| Indonesia → 42.5% (its capacity share) | 20% → 42.5% | ~7.1 Mt/yr |

These are arithmetic, not forecasts: they assume the non-EAF share is
all BF-BOF, ignore DRI, grid carbon intensity, and scrap availability
— which is exactly the constraint in findings 3 and 4. The point is
the size of the prize, and why scrap supply, not furnace technology,
is the binding limit.

## How to run

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
python src/build_clean_data.py   # rebuild data/ from data/raw/
python src/validate_data.py     # check every headline number
streamlit run app/app.py         # dashboard
```

The notebook (`notebooks/01_circular_carbon.ipynb`) reproduces the
charts and the scenario table. `src/download_sources.py` tries to
re-download the key open sources; publisher sites often block automated
downloads, so the transcribed tables in `data/raw/` are the source of
truth.

## Related work

This repo is the business/sustainability complement to
[`steel-industry-energy`](https://github.com/ahmadishamulayadyakmal/steel-industry-energy),
which models plant energy use with machine learning on UCI data. That
repo answers "how much energy does this plant use"; this one answers
"how much carbon does the route and the scrap supply decide". The
China production series is shared with
[`china-steel-overview`](https://github.com/ahmadishamulayadyakmal/china-steel-overview).

## Limitations

- Route intensities are worldsteel's 2024 reporting sample (scope
  1+2+3); individual mills vary widely with ore grade, coal, and grid mix.
- BIR recycled-share figures cover different country sets by edition;
  the 2023 shares and the 2025 shares are shown in separate rows, not
  mixed into one series.
- Indonesia's 80/20 production split is an AEER estimate reported by
  Eco-Business, not an official statistic; the 42.5% capacity figure
  is a different measure from a different database — the README keeps
  them apart for that reason.
- Scrap-use figures mix reported actuals (2016, 2020, 2022, 2025) with
  one flagged 2024 projection, modelled 2050 outlooks, and flagged
  H1 2026 partial-year figures; each row in the CSVs carries its own
  `value_type` and source.
- The analysis is descriptive, not causal.
