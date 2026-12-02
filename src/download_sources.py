"""Attempt to download the key open sources for this repo.

Many publisher sites block automated downloads from this VM's egress
(HTTP 403 is common, as in the sibling repos). The script therefore
never fails the build: it tries each URL, reports what it got, and the
transcribed tables in data/raw/ remain the source of truth — every value
there was checked against the browser-fetched text of the same documents
(see data/SOURCES.md).

Run from the repo root:  python src/download_sources.py
"""
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "raw" / "downloads"
OUT.mkdir(parents=True, exist_ok=True)

URLS = {
    "worldsteel-climate-policy-paper.pdf":
        "https://worldsteel.org/wp-content/uploads/Policy-Paper-climate-change-and-the-production-of-steel.pdf",
    "bir-world-steel-recycling-2023.html":
        "https://www.bir.org/members-area/world-mirrors/mirrors-ferrous/1000030286-world-steel-recycling-in-figures-january-december-2023-update",
}

HEADERS = {"User-Agent": "Mozilla/5.0 (steel-circular-carbon data check)"}


def main():
    for name, url in URLS.items():
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            (OUT / name).write_bytes(data)
            print(f"OK   {name}: {len(data)} bytes, HTTP {resp.status}")
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"FAIL {name}: {type(exc).__name__}: {exc}")
            print("     (transcribed tables in data/raw/ remain the source of truth)")


if __name__ == "__main__":
    main()
