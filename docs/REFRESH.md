# Data refresh — schedule and procedure

## Schedule

**Monthly check, first week of each month.** The check is a human
review driven by `src/refresh_data.py`; nothing here runs on a cron
job or auto-publishes. Each monthly run:

1. Run `python src/refresh_data.py` from the repo root (use the repo
   `.venv`). It prints the vintages currently in `data/`, probes
   whether the source pages answer, and re-runs the full pipeline
   (`build_clean_data` → `validate_data`).
2. Read the source pages it lists and confirm, for each one, whether a
   **new edition** exists — a new edition means a new report year or
   version, not just a page that loads. Record the outcome in
   `data/SOURCES.md` (vintage log), even when the answer is "no new
   edition".
3. If a new edition exists, transcribe its figures by hand into
   `data/raw/` (never by scraping numbers into a CSV directly),
   update `data/SOURCES.md` with the exact source, URL and access
   date, re-run the pipeline, update the README headline numbers to
   match the new outputs exactly, and re-run `src/validate_data.py`
   until it passes.

## Sources and their publication rhythm

| Source | New edition | What to look for |
|---|---|---|
| worldsteel climate policy paper | Irregular | Route CO2/GHG intensities (BF-BOF, scrap-EAF, DRI-EAF) |
| World Steel in Figures | June each year | Crude production, BOF/EAF shares (revises earlier years — record the revision) |
| BIR World Steel Recycling in Figures | Annual edition + mid-year update (~November) | Recycled use and shares by country; mid-year update is H1 only |
| IRENA iron and steel | Irregular | Energy intensities |
| Global Energy Monitor / AEER | Irregular | Indonesia capacity and expansion mix |

## Rules (non-negotiable)

- **Real data only.** No invented numbers. If two secondary summaries
  disagree on a figure, adopt neither — record the disagreement in
  `data/SOURCES.md` and wait for the primary table.
- **Partial-year figures are labelled partial-year.** H1 rows carry
  `value_type` "H1 … reported (Jan–Jun; not full-year)" and must
  never be compared with annual rows as if they were full years.
- **Estimates are labelled estimates.** A 2025 figure that is a
  worldsteel estimate stays labelled as one.
- **Do not invent a current-year full-year figure.** While a year is
  still in progress, only use published forecasts or partial-year
  figures, clearly labelled as such.
- **Scenarios are arithmetic, not forecasts.** They hold crude output
  constant and swap the EAF share; say so wherever they appear.
- **Labelling rule.** Never describe the project as a career-showcase
  item in repo names, READMEs or docs — lead with the case itself.
- **No large raw datasets or binaries** in the repo. Transcribed
  tables only (the two files under `data/raw/downloads/` are the
  cited source documents themselves).

## Last refresh

3 December 2026 — BIR 17th edition January–June 2026 update added
(H1 2026 rows, flagged partial-year); route intensities, production
series and scenarios unchanged; worldsteel 2025 world total
1,848.9 vs 1,849.4 Mt discrepancy recorded. See the vintage log at
the top of `data/SOURCES.md`.
