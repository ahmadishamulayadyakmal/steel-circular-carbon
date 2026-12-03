# Data sources

Access date for all sources: **3 December 2026** (refresh of the
2 December 2026 vintage). Values in `data/raw/` were transcribed from
the published sources below and checked against the browser-fetched
text of the same documents. In addition, the worldsteel policy paper
was downloaded live by `src/download_sources.py` on 2 December 2026
and its text extracted: the route intensities (BF-BOF 2.34, scrap-EAF
0.69, DRI-EAF 1.47 t CO2/t) and the 1.5 t CO2 / 1.4 t iron ore / 740 kg
coal / 120 kg limestone per tonne of scrap were verified against the
PDF itself. `src/build_clean_data.py` reproduces `data/` from
`data/raw/` and asserts the cross-checks.

## Vintage log — what changed in this refresh (3 December 2026)

- **BIR "World Steel Recycling in Figures", 17th edition, January–
  June 2026 update (2 November 2026) added** — partial-year rows in
  `recycled_use.csv`, all flagged `H1 2026 reported (Jan–Jun; not
  full-year)`: recycled use across key reporting markets 234.1 Mt
  (-0.7% YoY); China 101.32 Mt (-7.1%); India 22.5 Mt (+17%, crude
  87 Mt, share 25.9%); United States 29.4 Mt (+9.3%, crude 42.8 Mt,
  share 68.7%); Turkey 16.8 Mt (+4.8%); EU-27 38.138 Mt (-3.2%,
  crude 65.4 Mt, share 58.3%). Shares are recomputed from reported
  use / reported crude where both are published; Turkey's H1 crude
  was not verified, so its share is blank. These H1 rows are NOT
  full-year figures and must never be compared with annual rows as
  if they were.
- **No change to the route intensities, production series or
  scenarios.** The worldsteel climate policy paper has no newer
  edition; the 2024 intensities (BF-BOF 2.34, scrap-EAF 0.69,
  DRI-EAF 1.47 t CO2/t) stand. World crude steel 2025 is kept at
  1,848.9 Mt (World Steel in Figures 2026); worldsteel's January 2026
  monthly release gives a world total of 1,849.4 Mt for 2025 — a
  0.5 Mt coverage/rounding difference between two worldsteel
  publications, not a revision, so the WSIF figure is kept and the
  difference is recorded here.
- **Not adopted: secondary-summary 2025 shares.** One secondary
  summary of the BIR 17th edition reports Turkey's 2025 recycled
  share as 87.7% (this repo: 86.8% via SteelOrbis/SteelRadar
  summaries) and the US 2025 share as ~66.4% (this repo has no 2025
  US row). The summaries disagree with each other, so neither figure
  enters the CSVs until the BIR table itself is accessible.
- **Editions checked and not available (3 December 2026):** BIR
  "World Steel Recycling in Figures" 18th edition (2022–2026
  full-year, expected 2027); World Steel in Figures 2027 (expected
  June 2027); a newer worldsteel climate policy paper. No 2026
  full-year production, EAF-share or scrap figure exists yet — 2026
  is not over — so no 2026 annual figure is invented; H1 2026 is
  the latest published word and is labelled as partial-year.

## Route intensities — `route_intensity.csv`, `scrap_savings.csv`

- **World Steel Association, "Climate change and the production of iron
  and steel" (policy paper).** CO2 and GHG per tonne of crude steel by
  route, 2024 data, scope 1+2+3 as reported by worldsteel: BF-BOF 2.34 /
  2.66, scrap-EAF 0.69 / 0.71, DRI-EAF (natural gas) 1.47 / 1.66 t/t;
  world average CO2 1.92, GHG 2.18 t/t. Same paper: every tonne of scrap
  used avoids 1.5 t CO2 and the consumption of 1.4 t iron ore, 740 kg
  coal and 120 kg limestone.
  URL: https://worldsteel.org/wp-content/uploads/Policy-Paper-climate-change-and-the-production-of-steel.pdf
- **IRENA, "Iron and steel" (Decarbonising hard-to-abate sectors).**
  Energy intensity 2023: BF-BOF ~24.2 GJ/t, DRI-EAF ~23.13 GJ/t crude
  steel cast (citing WSA 2024c); scrap-EAF ~0.7 t CO2/t.
  URL: https://www.irena.org/Decarbonising-hard-to-abate-sectors-with-renewables-Enablers-and-recommendations/Industry-sector/Iron-and-steel
- **World Steel in Figures 2026, sustainability indicators** (via the
  sibling repo `china-steel-overview`, `data/decarbonization.csv`):
  world average energy intensity 20.95 GJ/t crude steel, 2024.

## Production and routes by country — `production.csv`, `country_routes.csv`

- **World Steel in Figures 2026** (via `china-steel-overview`):
  crude steel production 2015–2025 and BOF/EAF shares 2025. 2025 China
  (960.8 Mt) and Indonesia (19.0 Mt) figures are worldsteel estimates.
  2024 EAF shares: world 29.1% (worldsteel via GMK Center), China 10.2%.

## Recycled steel use — `recycled_use.csv`, `recycled_share.csv`

- **Bureau of International Recycling (BIR), "World Steel Recycling in
  Figures", January–December 2023 update.** ~630 Mt of recycled steel
  used each year in global steel production, preventing almost 950 Mt
  of CO2; recycled share of crude production 2023: China 22.2%, EU-27
  58.2%, USA 70.3%, Japan 36.8%, Turkey 86.3%, Korea 39.9%, Russia 41.1%.
  China recycled use 215.31 Mt in 2022.
  URL: https://www.bir.org/members-area/world-mirrors/mirrors-ferrous/1000030286-world-steel-recycling-in-figures-january-december-2023-update
- **BIR, "World Steel Recycling in Figures", 17th edition (2021–2025)**,
  via SteelOrbis / SteelRadar summaries: China recycled use 227 Mt in
  2025 (+8.3%), 23.6% of its crude output; Turkey 86.8%; total recycled
  use in covered countries 480 Mt in 2025; global ~630 Mt/yr estimate
  repeated; DRI output ~153 Mt in 2025.
- **BIR, "World Steel Recycling in Figures", 17th edition,
  January–June 2026 update (2 November 2026)**, via BIR reporting
  summaries: recycled use across key reporting markets 234.1 Mt in
  H1 2026 (-0.7% YoY); China 101.32 Mt (-7.1%); India 22.5 Mt (+17%);
  United States 29.4 Mt (+9.3%); Turkey 16.8 Mt (+4.8%); EU-27
  38.138 Mt (-3.2%). Global crude steel H1 2026: 931.5 Mt (-0.7%).
  All H1 2026 rows are flagged as partial-year in the data — see the
  vintage log above.
- **BIR 2021 via ANU policy brief "China's green steel plans":** China
  scrap use 90 Mt in 2016 → 220 Mt in 2020 (20.7% of crude output).
- **SteelRadar, "China's scrap consumption rate is expected to decrease
  in 2024":** 2024 consumption projected at 236.42 Mt (77.9 Mt in EAF).
  This is an analyst projection, flagged as such in the data — not a
  reported actual.

## Indonesia — `indonesia.csv`

- **Asia-Europe Environment and Energy Research (AEER), via
  Eco-Business, "Indonesia's steel boom risks emissions spike" (2025):**
  crude steel ~16.8 Mt in 2023; ~80% BF-BOF / ~20% EAF production;
  output could grow twelvefold by 2060, emissions 11.7x from 2023 if
  coal-based production continues.
  URL: https://www.eco-business.com/news/indonesias-steel-boom-risks-emissions-spike/
- **Global Energy Monitor (GEM) database, via LSE Grantham Research
  Institute, "Asia's steel expansion is creating carbon lock-in"
  (2025):** Indonesia EAF 42.5% of current capacity, only 5.4% of
  planned expansion EAF; India/Indonesia/Malaysia/Vietnam plan 466
  Mtpa of new capacity, only 12.8% (60 Mtpa) EAF.
  URL: https://www.lse.ac.uk/granthaminstitute/news/asias-steel-expansion-is-creating-carbon-lock-in/

## China scrap outlook — `china_scrap_outlook.csv`

- **Global Efficiency Intelligence, "China's Steel Transformation: From
  Blast Furnaces to Electric Arc Furnaces":** modelled scenarios —
  scrap use 224 Mt in 2020 → 397 Mt by 2050 (business as usual, −383
  Mt CO2/yr vs 2020) and 487 Mt by 2050 (net zero, −657 Mt CO2/yr).
  Modelled, not observed.
  URL: https://www.globalefficiencyintel.com/chinas-steel-transformation-from-blast-furnaces-to-electric-arc-furnaces
- **China industrial resource-recycling plan target as reported by
  UDFSpace:** steel scrap recovery targeted at 300 Mt/yr by 2030.
  Secondary source; flagged as a reported plan target.
  URL: https://udfspace.com/article/5756871584092372.html

## Scenarios — `scenarios.csv`

Derived in `src/build_clean_data.py` from the worldsteel route
intensities above. Not observed data and not a forecast: crude output
is held constant and the EAF share is swapped. The 41% world scenario
uses the BCG/SteelRadar projection that EAF will exceed 41% of
steelmaking *capacity* by 2030, applied illustratively as a production
share — the assumption is stated in the file.
