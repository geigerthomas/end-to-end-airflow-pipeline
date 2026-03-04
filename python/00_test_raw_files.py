from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

files = list(RAW.glob("*.csv"))
print("Raw files found:")
for f in files:
    print("-", f.name)