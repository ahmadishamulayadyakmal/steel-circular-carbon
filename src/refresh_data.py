"""Monthly data-refresh check for this repo.

What it does
------------
1. Prints the vintages currently in data/ (so a human can see what the
   repo is standing on).
2. Lightly checks whether the known source pages answer: a HEAD
   request to each canonical source URL. A page that answers is NOT
   proof of a new edition -- it only tells the reviewer the publisher
   is reachable; the reviewer still has to read the page and confirm
   the edition, year and figures before touching any CSV. A failed
   request is reported, never fatal.
3. Re-runs the full local pipeline (build_clean_data -> validate_data)
   so the shipped CSVs always match the code in src/.

What it never does: download or transcribe data by itself, invent a
figure, or push anything. New numbers are transcribed by a human from
the published source into data/raw/, with the source, URL and access
date recorded in data/SOURCES.md (see docs/REFRESH.md). Note
src/download_sources.py already tries to re-download the key open
sources; publisher sites often block automated downloads, so the
transcribed tables in data/raw/ are the source of truth.

Run from the repo root, monthly (see docs/REFRESH.md):

    python src/refresh_data.py

Exit code is 0 when the pipeline passes; non-zero only when the local
build/validate pipeline itself fails.
"""

import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

SOURCES = [
    ("worldsteel — climate change and steel production (policy paper)",
     "https://worldsteel.org/wp-content/uploads/Policy-Paper-climate-change-and-the-production-of-steel.pdf"),
    ("World Steel in Figures (latest edition)",
     "https://worldsteel.org/data/world-steel-in-figures/world-steel-in-figures-2026/"),
    ("BIR — World Steel Recycling in Figures",
     "https://www.bir.org/members-area/world-mirrors/mirrors-ferrous/1000030286-world-steel-recycling-in-figures-january-december-2023-update"),
    ("IRENA — iron and steel",
     "https://www.irena.org/Decarbonising-hard-to-abate-sectors-with-renewables-Enablers-and-recommendations/Industry-sector/Iron-and-steel"),
]

NOT_YET_PUBLISHED = [
    "BIR World Steel Recycling in Figures 18th edition (2022-2026 full-year, expected 2027)",
    "World Steel in Figures 2027 (expected June 2027)",
    "A newer worldsteel climate policy paper (route intensities)",
    "Any 2026 full-year production, EAF-share or scrap figure (2026 is not over)",
]


def show_vintages():
    import pandas as pd

    prod = pd.read_csv(DATA / "production.csv")
    recycled = pd.read_csv(DATA / "recycled_use.csv")
    print("Current vintages in data/:")
    print(f"  Crude steel production: {int(prod['year'].min())}-"
          f"{int(prod['year'].max())} (world "
          f"{prod.iloc[-1]['world_mt']} Mt in {int(prod.iloc[-1]['year'])})")
    print(f"  Recycled use rows: {len(recycled)} "
          f"({int(recycled['year'].min())}-"
          f"{int(recycled['year'].max())}; "
          f"{len(recycled[recycled['year'] == 2026])} flagged H1 2026)")


def check_sources():
    print("\nSource reachability (a 200 only means the page answers -- "
          "read it to confirm the edition):")
    for label, url in SOURCES:
        try:
            req = urllib.request.Request(url, method="HEAD",
                                         headers={"User-Agent": "Muse-refresh-check/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                print(f"  OK   {resp.status}  {label}")
        except Exception as exc:  # noqa: BLE001 -- reported, not fatal
            print(f"  SKIP {label}: {exc.__class__.__name__} (check manually)")
    print("\nNot yet published -- do not invent figures from these:")
    for item in NOT_YET_PUBLISHED:
        print(f"  - {item}")


def run_pipeline():
    print("\nRe-running the local pipeline:")
    steps = [
        [sys.executable, "src/build_clean_data.py"],
        [sys.executable, "src/validate_data.py"],
    ]
    for cmd in steps:
        print(f"  $ {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True,
                                text=True)
        print(result.stdout, end="")
        if result.returncode != 0:
            print(result.stderr, end="")
            print(f"FAILED: {' '.join(cmd)}")
            return 1
    print("Pipeline passed.")
    return 0


def main():
    show_vintages()
    check_sources()
    return run_pipeline()


if __name__ == "__main__":
    raise SystemExit(main())
