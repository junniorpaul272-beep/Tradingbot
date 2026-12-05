"""Convert dukascopy-node JSON output into the same JSONL layout as your GBPUSD files:
{"datetime": "2020-03-18 15:05:00", "open": "1.17710", "high": "...", "low": "...", "close": "..."}
Timestamps are UTC (Dukascopy). Several download files of the same pair/timeframe (e.g. one per year)
are merged into one file, sorted, with duplicates removed.
Usage: python convert_dukascopy.py <input_dir> <output_dir> [filename_suffix]
Example suffix "_2010-2020" gives GBPUSD_5m_2010-2020_jsonl.txt (so it never overwrites your existing files).
"""
import sys, re, json, glob, os
from datetime import datetime, timezone

TF = {"m5": "5m", "m15": "15m", "h1": "1h"}

def decimals(instr):
    return 3 if instr.endswith("jpy") or instr.startswith("xau") else 5

def main(indir, outdir, suffix=""):
    os.makedirs(outdir, exist_ok=True)
    groups = {}
    for path in sorted(glob.glob(os.path.join(indir, "*.json"))):
        m = re.match(r"([a-z]+)-(m5|m15|h1)-", os.path.basename(path))
        if not m: continue
        groups.setdefault(m.groups(), []).extend(json.load(open(path)))
    for (instr, tf), rows in groups.items():
        d = decimals(instr)
        out = os.path.join(outdir, f"{instr.upper()}_{TF[tf]}{suffix}_jsonl.txt")
        seen, n = set(), 0
        with open(out, "w") as f:
            for r in sorted(rows, key=lambda r: r["timestamp"]):
                if r["timestamp"] in seen: continue
                seen.add(r["timestamp"])
                dt = datetime.fromtimestamp(r["timestamp"]/1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
                f.write(json.dumps({"datetime": dt, **{k: f"{r[k]:.{d}f}" for k in ("open","high","low","close")}}) + "\n")
                n += 1
        print(out, n, "rows")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
