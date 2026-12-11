"""Check registry.json, and that a pull request changes only the files contributors should edit.

    python tools/check.py                 # check registry.json
    python tools/check.py --changed a b   # also fail if any listed path is a generated file

Generated files (README.md lists, data/stats.json, docs/index.html) are rebuilt after each merge by
.github/workflows/build.yml, so pull requests that edit them would clash with each other.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERATED = {"README.md", "data/stats.json", "docs/index.html"}
SECTIONS = {"jurisdiction", "framework", "tool", "approach", "list", "data"}
REGIONS = {"Multi-jurisdiction", "Americas", "Europe", "Asia and Pacific", "Africa"}


def problems(reg):
    out, seen = [], set()
    methods = reg.get("methods", {})
    for i, e in enumerate(reg.get("entries", []), 1):
        name = e.get("repo") or e.get("url") or f"entry {i}"
        where = f"{name}:"
        if bool(e.get("repo")) == bool(e.get("url")):
            out.append(f"{where} give exactly one of 'repo' (GitHub owner/name) or 'url'")
        if e.get("repo") and not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", e["repo"]):
            out.append(f"{where} 'repo' must look like owner/name")
        if e.get("url") and not e["url"].startswith("https://"):
            out.append(f"{where} 'url' must start with https://")
        k = name.lower()
        if k in seen:
            out.append(f"{where} listed twice")
        seen.add(k)
        if e.get("section") not in SECTIONS:
            out.append(f"{where} 'section' must be one of {', '.join(sorted(SECTIONS))}")
        if e.get("section") == "jurisdiction":
            if e.get("region") not in REGIONS:
                out.append(f"{where} 'region' must be one of {', '.join(sorted(REGIONS))}")
            if not e.get("jurisdiction"):
                out.append(f"{where} 'jurisdiction' is required")
        elif "region" in e or "jurisdiction" in e:
            out.append(f"{where} 'region' and 'jurisdiction' are for jurisdiction entries only")
        if not (e.get("covers") or "").strip():
            out.append(f"{where} 'covers' is required")
        elif len(e["covers"].split()) > 20:
            out.append(f"{where} keep 'covers' under 20 words")
        for m in [x.strip() for x in e.get("method", "").split(",") if x.strip()]:
            if m not in methods:
                out.append(f"{where} method '{m}' is not in the 'methods' list at the top of registry.json; add it there with its formalism")
        extra = set(e) - {"repo", "url", "section", "region", "jurisdiction", "covers", "method"}
        if extra:
            out.append(f"{where} unknown field(s): {', '.join(sorted(extra))}")
    return out


def main():
    try:
        reg = json.load(open(os.path.join(ROOT, "registry.json"), encoding="utf-8"))
    except json.JSONDecodeError as err:
        print(f"registry.json is not valid JSON: {err}")
        return 1
    out = problems(reg)
    if "--changed" in sys.argv:
        changed = sys.argv[sys.argv.index("--changed") + 1:]
        for p in sorted(set(changed) & GENERATED):
            out.append(f"{p} is generated after each merge; please leave it out of the pull request and edit registry.json only")
    for p in out:
        print("-", p)
    print(f"{len(reg.get('entries', []))} entries, {len(out)} problem(s)")
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
