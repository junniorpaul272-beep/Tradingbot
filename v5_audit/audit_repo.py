#!/usr/bin/env python3
"""READ-ONLY repository audit for the v5 rework. It changes nothing in your repo except writing two report files:
   v5_audit/AUDIT_MANIFEST.md   (human readable)   and   v5_audit/AUDIT_MANIFEST.json   (machine readable)
For every file it records what it is, how big, what it imports, who imports it, which workflows run it, which data files it
reads or mentions, which environment variables / network calls it uses. Secrets VALUES are never read or printed (only the NAMES
of environment variables). Usage:  python v5_audit/audit_repo.py [repo_root]"""
import os, sys, ast, json, re, collections
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "v5_audit"}
TS_KEYS = ("ts", "timestamp", "time", "datetime", "utc", "date", "created", "created_at", "scan_time", "opened")
NET_HINTS = ("requests", "urllib", "http.client", "aiohttp", "websocket", "telegram", "httpx")
files = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP_DIRS]
    for f in fn:
        p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT).replace("\\", "/")
        try: size = os.path.getsize(p)
        except OSError: continue
        files.append((rel, size))
files.sort()


def category(rel):
    if rel.startswith(".github/workflows/"): return "workflow"
    e = os.path.splitext(rel)[1].lower()
    if e == ".py": return "test" if os.path.basename(rel).startswith("test_") else "python"
    if e == ".jsonl": return "log_jsonl"
    if e == ".json" or rel.endswith((".json.bak",)): return "json"
    if e in (".md", ".txt", ".rst"): return "doc"
    if e in (".yml", ".yaml"): return "yaml"
    if e == ".csv": return "csv"
    return "other"


def jsonl_info(path):
    n = 0; first = last = None
    try:
        with open(path, "rb") as f:
            for line in f:
                if not line.strip(): continue
                n += 1
                if first is None: first = line
                last = line
    except OSError: return dict(lines=None)
    def stamp(b):
        try: d = json.loads(b)
        except Exception: return None
        if isinstance(d, dict):
            for k in TS_KEYS:
                if k in d and isinstance(d[k], (str, int, float)): return f"{k}={d[k]}"
            return "keys=" + ",".join(list(d)[:8])
        return None
    return dict(lines=n, first=stamp(first) if first else None, last=stamp(last) if last else None)


def json_info(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception: return dict(note="unreadable/too big/invalid")
    if isinstance(d, dict): return dict(type="dict", top_keys=list(d)[:12], n_keys=len(d))
    if isinstance(d, list): return dict(type="list", n=len(d))
    return dict(type=type(d).__name__)


# ---------- python modules ----------
modnames = {}
for rel, _ in files:
    if rel.endswith(".py"):
        parts = rel[:-3].split("/")
        modnames[".".join(parts)] = rel; modnames[parts[-1]] = modnames.get(parts[-1], rel)
py = {}
for rel, size in files:
    if not rel.endswith(".py"): continue
    try: src = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read(); tree = ast.parse(src)
    except SyntaxError as e: py[rel] = dict(error=f"syntax error line {e.lineno}"); continue
    imports, internal = set(), set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names: imports.add(a.name.split(".")[0])
        elif isinstance(n, ast.ImportFrom) and n.module: imports.add(n.module.split(".")[0])
    for m in imports:
        if m in modnames and modnames[m] != rel: internal.add(modnames[m])
    funcs = [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    classes = [n.name for n in tree.body if isinstance(n, ast.ClassDef)]
    doc = (ast.get_docstring(tree) or "").strip().split("\n")[0][:160]
    strs = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    datafiles = sorted(s for s in strs if re.fullmatch(r"[\w./-]+\.(jsonl|json|csv|md|txt|bak)", s))[:25]
    envs = sorted(set(re.findall(r"os\.(?:environ(?:\.get)?\(?\[?|getenv\()\s*['\"]([A-Z0-9_]+)['\"]", src)))
    writes = len(re.findall(r"open\([^)]*['\"][wa]b?['\"]", src))
    py[rel] = dict(loc=src.count("\n") + 1, size=size, doc=doc, n_funcs=len(funcs), n_classes=len(classes), funcs=funcs[:14], imports_external=sorted(i for i in imports if i not in modnames and i not in sys.stdlib_module_names)[:15],
                   imports_internal=sorted(internal), data_files=datafiles, env_vars=envs, network=sorted(h for h in NET_HINTS if h in imports or h in src)[:5], file_writes=writes,
                   has_main=("__main__" in src))
rev = collections.defaultdict(list)
for k, v in py.items():
    for t in v.get("imports_internal", []): rev[t].append(k)
# ---------- workflows ----------
wf = {}
for rel, size in files:
    if not rel.startswith(".github/workflows/"): continue
    txt = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read()
    scripts = sorted(set(re.findall(r"python3?\s+(?:-u\s+)?([\w./-]+\.py)", txt)))
    secrets = sorted(set(re.findall(r"secrets\.([A-Za-z0-9_]+)", txt)))
    wf[rel] = dict(name=(re.search(r"^name:\s*(.+)$", txt, re.M) or [None, ""])[1].strip(), size=size, dispatch="workflow_dispatch" in txt, schedule=bool(re.search(r"^\s*schedule:", txt, re.M)),
                   scripts=scripts, secrets=secrets, pushes=("git push" in txt), commits_files=sorted(set(re.findall(r"git add (?:-f )?(.+)", txt)))[:6], concurrency=(re.search(r"group:\s*(\S+)", txt) or [None, None])[1])
for k, v in py.items(): v["run_by_workflows"] = sorted(w for w, i in wf.items() if k in i["scripts"] or os.path.basename(k) in [os.path.basename(s) for s in i["scripts"]])
# ---------- data/state/log files ----------
data = {}
for rel, size in files:
    c = category(rel)
    if c == "log_jsonl": data[rel] = dict(cat=c, size=size, **jsonl_info(os.path.join(ROOT, rel)))
    elif c == "json" and size < 40_000_000: data[rel] = dict(cat=c, size=size, **json_info(os.path.join(ROOT, rel)))
    elif c in ("csv", "doc", "other", "yaml") and not rel.startswith(".github/"): data[rel] = dict(cat=c, size=size)
for rel, d in data.items():
    d["referenced_by"] = sorted(k for k, v in py.items() if os.path.basename(rel) in v.get("data_files", []))[:10]
# ---------- output ----------
cats = collections.Counter(category(r) for r, _ in files)
out = dict(root=os.path.basename(ROOT), n_files=len(files), categories=dict(cats), python=py, reverse_imports={k: sorted(v) for k, v in rev.items()}, workflows=wf, data=data)
os.makedirs(os.path.join(ROOT, "v5_audit"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "v5_audit/AUDIT_MANIFEST.json"), "w"), indent=1)
L = [f"# Repository audit manifest ({out['root']})", "", f"Files scanned: {len(files)}  |  " + ", ".join(f"{k}: {v}" for k, v in sorted(cats.items())), "",
     "## Workflows", "", "| Workflow | Trigger | Scripts run | Secrets | Pushes | Concurrency |", "|---|---|---|---|---|---|"]
for k, v in wf.items(): L.append(f"| {os.path.basename(k)} | {'dispatch' if v['dispatch'] else ''}{' schedule' if v['schedule'] else ''} | {', '.join(v['scripts'])} | {', '.join(v['secrets'])} | {'yes' if v['pushes'] else ''} | {v['concurrency'] or ''} |")
L += ["", "## Python modules (largest first)", "", "| Module | LOC | Funcs/Classes | Imported by | Run by workflow | Env vars | Network | Writes | Purpose (docstring) |", "|---|---|---|---|---|---|---|---|---|"]
for k, v in sorted(py.items(), key=lambda kv: -kv[1].get("loc", 0)):
    if "error" in v: L.append(f"| {k} | - | {v['error']} |"); continue
    L.append(f"| {k} | {v['loc']} | {v['n_funcs']}/{v['n_classes']} | {len(rev.get(k, []))} | {', '.join(os.path.basename(w) for w in v['run_by_workflows'])} | {', '.join(v['env_vars'])} | {', '.join(v['network'])} | {v['file_writes']} | {v['doc'].replace('|', '/')} |")
L += ["", "## Internal import graph (module -> imports)", ""]
for k, v in sorted(py.items()):
    if v.get("imports_internal"): L.append(f"- `{k}` -> " + ", ".join(f"`{i}`" for i in v["imports_internal"]))
L += ["", "## Data, logs and state files", "", "| File | Kind | Size KB | Lines/keys | First | Last | Read/mentioned by |", "|---|---|---|---|---|---|---|"]
for k, v in sorted(data.items(), key=lambda kv: -kv[1]["size"]):
    L.append(f"| {k} | {v['cat']} | {v['size'] // 1024} | {v.get('lines', v.get('n_keys', v.get('n', '')))} | {v.get('first', '') or ''} | {v.get('last', '') or ''} | {', '.join(v['referenced_by'])} |")
L += ["", "## Function inventory per module (first 14 top-level names)", ""]
for k, v in sorted(py.items()):
    if v.get("funcs"): L.append(f"- `{k}`: " + ", ".join(v["funcs"]))
open(os.path.join(ROOT, "v5_audit/AUDIT_MANIFEST.md"), "w").write("\n".join(L) + "\n")
print(f"Audit done: {len(files)} files, {len(py)} python modules, {len(wf)} workflows -> v5_audit/AUDIT_MANIFEST.md")
      
