"""Convert dukascopy-node JSON output into the same JSONL layout as your GBPUSD files:
{"datetime": "2020-03-18 15:05:00", "open": "1.17710", "high": "...", "low": "...", "close": "..."}
Timestamps are UTC (Dukascopy). Usage: python convert_dukascopy.py <input_dir> <output_dir>
"""
import sys, re, json, glob, os
from datetime import datetime, timezone

def decimals(instr):  # price precision as strings
    return 3 if instr.endswith("jpy") or instr.startswith("xau") else 5

def main(indir, outdir):
    os.makedirs(outdir, exist_ok=True)
    for path in sorted(glob.glob(os.path.join(indir, "*.json"))):
        m = re.match(r"([a-z]+)-(m5|m15|h1)-", os.path.basename(path))
        if not m: continue
        instr, tf = m.groups()
        rows = json.load(open(path))
        seen, d = set(), decimals(instr)
        out = os.path.join(outdir, f"{instr.upper()}_{tf.replace('h1','1h').replace('m5','5m').replace('m15','15m')}_jsonl.txt")
        n = 0
        with open(out, "w") as f:
            for r in sorted(rows, key=lambda r: r["timestamp"]):
                if r["timestamp"] in seen: continue
                seen.add(r["timestamp"])
                dt = datetime.fromtimestamp(r["timestamp"]/1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
                f.write(json.dumps({"datetime": dt, **{k: f"{r[k]:.{d}f}" for k in ("open","high","low","close")}}) + "\n")
                n += 1
        print(out, n, "rows")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
