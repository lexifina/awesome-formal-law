"""Rebuild the lists in README.md from registry.json, with stars and licences from GitHub (and GitLab).

    python tools/build.py            # fetch fresh counts, write data/stats.json, README.md and docs/index.html
    python tools/build.py --offline  # reuse data/stats.json

A token is read from GITHUB_TOKEN, or from `gh auth token` when the GitHub CLI is signed in.
An entry has either `repo` (GitHub owner/name) or `url` (a project hosted elsewhere; GitLab URLs get counts too).
Only the text between the list markers in README.md is rewritten. docs/index.html (served by GitHub Pages) is the
same list as one table that can be sorted and filtered.
"""
import datetime, html, json, os, subprocess, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "registry.json")
STATS = os.path.join(ROOT, "data", "stats.json")
README = os.path.join(ROOT, "README.md")
PAGE = os.path.join(ROOT, "docs", "index.html")
PAGE_URL = "https://lexifina.github.io/awesome-formal-law/"
START, END = "<!-- list:start -->", "<!-- list:end -->"

REGIONS = ["Multi-jurisdiction", "Americas", "Europe", "Asia and Pacific", "Africa"]
SECTIONS = [
    ("framework", "Frameworks and templates", "Lean libraries and templates for legal rules, not tied to one jurisdiction."),
    ("tool", "Tools", "Search, comparison, testing and analysis around formalisations."),
    ("approach", "Other languages and engines", "Rules as code outside Lean. Older and wider than the Lean projects; a selection, not a survey."),
    ("data", "Data sources", "Law text and test data kept by Lexifina, which maintains this list, for anyone who wants to build their own formalisation."),
    ("list", "Other lists", "Lists that overlap with this one."),
]


def token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return None


GITLAB_SPDX = {"mit": "MIT", "apache-2.0": "Apache-2.0", "gpl-3.0": "GPL-3.0", "agpl-3.0": "AGPL-3.0",
               "lgpl-3.0": "LGPL-3.0", "bsd-3-clause": "BSD-3-Clause", "bsd-2-clause": "BSD-2-Clause",
               "mpl-2.0": "MPL-2.0", "eupl-1.2": "EUPL-1.2", "cc0-1.0": "CC0-1.0", "unlicense": "Unlicense"}


def key(e):
    return e.get("repo") or e["url"]


def get(url, headers):
    req = urllib.request.Request(url, headers={"User-Agent": "awesome-formal-law", **headers})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch_github(repo, tok):
    h = {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})}
    try:
        d = get(f"https://api.github.com/repos/{repo}", h)
    except urllib.error.HTTPError as e:
        return {"missing": True, "status": e.code}
    out = {
        "full_name": d["full_name"], "stars": d["stargazers_count"], "forks": d["forks_count"],
        "license": (d.get("license") or {}).get("spdx_id"), "created": d["created_at"][:10],
        "pushed": d["pushed_at"][:10], "archived": d["archived"], "language": d.get("language"),
    }
    try:  # count the .lean files on the default branch; a truncated tree gives a lower bound
        t = get(f"https://api.github.com/repos/{d['full_name']}/git/trees/{urllib.parse.quote(d['default_branch'])}?recursive=1", h)
        paths = [x["path"] for x in t.get("tree", []) if x.get("type") == "blob"]
        out.update(lean_files=sum(p.endswith(".lean") for p in paths), files=len(paths), truncated=bool(t.get("truncated")))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
        pass
    return out


def fetch_url(url):
    u = urllib.parse.urlparse(url)
    path = u.path.strip("/")
    if u.netloc != "gitlab.com":
        return {"full_name": path, "host": u.netloc}
    try:
        d = get(f"https://gitlab.com/api/v4/projects/{urllib.parse.quote(path, safe='')}?license=true", {})
    except urllib.error.HTTPError as e:
        return {"missing": True, "status": e.code}
    lic = (d.get("license") or {}).get("key")
    return {
        "full_name": d["path_with_namespace"], "host": "gitlab.com", "stars": d["star_count"],
        "forks": d.get("forks_count"), "license": GITLAB_SPDX.get(lic, (d.get("license") or {}).get("name")),
        "created": d["created_at"][:10], "pushed": d["last_activity_at"][:10], "archived": d.get("archived", False),
    }


def fetch(e, tok):
    return fetch_github(e["repo"], tok) if e.get("repo") else fetch_url(e["url"])


def licence(spdx):
    return "see repo" if not spdx or spdx == "NOASSERTION" else spdx


def cell(s):
    return s.replace("|", "\\|")


def lean_count(s):
    n = s.get("lean_files")
    return "" if n is None else f"{n:,}" + ("+" if s.get("truncated") else "")


def cells(e, s):
    covers = e["covers"] + (f" ({e['method']})" if e.get("method") else "")
    if e.get("repo"):
        name = s.get("full_name", e["repo"])
        link = f"[{name}](https://github.com/{name})"
    else:
        u = urllib.parse.urlparse(e["url"])
        name = s.get("full_name") or u.path.strip("/")
        link = f"[{name}]({e['url']}) ({ {'gitlab.com': 'GitLab'}.get(u.netloc, u.netloc) })"
    return [link, cell(covers), licence(s.get("license")), str(s.get("stars", "")), lean_count(s)]


def table(entries, stats, first_col=None):
    """A Markdown table with aligned pipes, as remark-lint (and so awesome-lint) expects."""
    head = (["Where"] if first_col else []) + ["Project", "Covers", "Licence", "★", "Lean files"]
    body = [([cell(e["jurisdiction"])] if first_col else []) + cells(e, stats.get(key(e), {})) for e in entries]
    widths = [max(3, *(len(r[i]) for r in [head] + body)) for i in range(len(head))]
    line = lambda r: "| " + " | ".join(c.ljust(w) for c, w in zip(r, widths)) + " |"
    return [line(head), "| " + " | ".join("-" * w for w in widths) + " |"] + [line(r) for r in body]


def main():
    reg = json.load(open(REGISTRY, encoding="utf-8"))["entries"]
    offline = "--offline" in sys.argv
    stats = json.load(open(STATS, encoding="utf-8")) if os.path.exists(STATS) else {}
    if not offline:
        tok = token()
        with ThreadPoolExecutor(8) as ex:
            stats = dict(zip([key(e) for e in reg], ex.map(lambda e: fetch(e, tok), reg)))
        stats["_checked"] = datetime.date.today().isoformat()
        os.makedirs(os.path.dirname(STATS), exist_ok=True)
        json.dump(stats, open(STATS, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

    missing = [key(e) for e in reg if stats.get(key(e), {}).get("missing")]
    for m in missing:
        print("not found, left out:", m, file=sys.stderr)
    live = [e for e in reg if key(e) not in missing]
    stars = lambda e: -(stats.get(key(e), {}).get("stars") or 0)

    juris = [e for e in live if e["section"] == "jurisdiction"]
    places = {e["jurisdiction"].split(":")[0] for e in juris if e["region"] != "Multi-jurisdiction"}
    eu = "European Union" in places
    where = f"{len(places) - eu} countries" + (" and the EU" if eu else "")
    out = [f"{len(live)} projects. {len(juris)} of them formalise the law of {where}, with their states and cities, "
           f"or of many places at once. Licences and stars as GitHub or GitLab report them on {stats.get('_checked', '?')}.", ""]
    for region in REGIONS:
        rows = sorted([e for e in juris if e["region"] == region], key=lambda e: (e["jurisdiction"], stars(e)))
        if region != "Multi-jurisdiction":
            # order countries by first appearance in the registry, cities after their country
            order = []
            for e in juris:
                c = e["jurisdiction"].split(":")[0]
                if e["region"] == region and c not in order:
                    order.append(c)
            rows.sort(key=lambda e: (order.index(e["jurisdiction"].split(":")[0]), ":" in e["jurisdiction"],
                                     e["jurisdiction"], stars(e)))
        out += [f"### {region}", ""] + table(rows, stats, first_col="Where") + [""]
    for sec, title, blurb in SECTIONS:
        rows = sorted([e for e in live if e["section"] == sec], key=stars)
        out += [f"## {title}", "", blurb, ""] + table(rows, stats) + [""]

    text = open(README, encoding="utf-8").read()
    a, b = text.index(START) + len(START), text.index(END)
    text = text[:a] + "\n" + "\n".join(out) + "\n" + text[b:]
    open(README, "w", encoding="utf-8", newline="\n").write(text)
    write_page(live, stats)
    print(f"README.md and docs/index.html: {len(live)} projects, {len(missing)} missing")


KIND = {"jurisdiction": "Formalisation", "framework": "Framework", "tool": "Tool", "approach": "Language or engine",
        "data": "Data source", "list": "List"}


def method_names(e):
    """The languages or engines an entry uses; Lean 4 unless the entry says otherwise. Data sources and lists have none."""
    if e["section"] in ("list", "data"):
        return []
    return [m.strip() for m in e.get("method", "Lean 4").split(",")]


def write_page(live, stats):
    """docs/index.html: every entry in one table, sortable by any column and filterable, with no external requests."""
    families = json.load(open(REGISTRY, encoding="utf-8")).get("methods", {})
    unmapped = sorted({m for e in live for m in method_names(e)} - set(families))
    for m in unmapped:
        print("method not in registry.json 'methods', listed as Other:", m, file=sys.stderr)
    rows = []
    for e in live:
        s = stats.get(key(e), {})
        name = s.get("full_name") or e.get("repo") or urllib.parse.urlparse(e["url"]).path.strip("/")
        ms = method_names(e)
        rows.append({"p": name, "u": f"https://github.com/{name}" if e.get("repo") else e["url"],
                     "k": KIND[e["section"]], "w": e.get("jurisdiction") or KIND[e["section"]],
                     "r": e.get("region", ""), "x": e["jurisdiction"].split(":")[0] if e.get("region") not in (None, "Multi-jurisdiction") else "",
                     "c": e["covers"], "m": ms, "f": sorted({families.get(m, "Other") for m in ms}),
                     "l": licence(s.get("license")), "s": s.get("stars") or 0, "n": s.get("lean_files"),
                     "t": bool(s.get("truncated")), "d": s.get("created", "")})
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    order = json.dumps({"k": list(KIND.values()), "r": REGIONS}, ensure_ascii=False)
    checked = html.escape(stats.get("_checked", "?"))
    os.makedirs(os.path.dirname(PAGE), exist_ok=True)
    open(PAGE, "w", encoding="utf-8", newline="\n").write(
        PAGE_TEMPLATE.replace("{DATA}", data).replace("{ORDER}", order).replace("{CHECKED}", checked).replace("{COUNT}", str(len(rows))))


PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Awesome Formal Law</title>
<style>
body{font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;color:#1f2328;margin:28px auto;max-width:1400px;padding:0 20px}
h1{font-size:22px;font-weight:600;margin:0 0 4px} p{color:#59636e;margin:0 0 14px} a{color:#0969da;text-decoration:none} a:hover{text-decoration:underline}
.f{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
input,select{font:inherit;font-size:13px;padding:5px 10px;border:1px solid #d0d7de;border-radius:999px;background:#fff;color:#1f2328}
input{width:240px} label{display:inline-flex;flex-direction:column;gap:2px;font-size:12px;color:#59636e}
button{font:inherit;font-size:13px;padding:5px 12px;border:1px solid #d0d7de;border-radius:999px;background:#f6f8fa;cursor:pointer;align-self:flex-end}
#n{font-size:13px;color:#59636e;align-self:flex-end;padding-bottom:6px}
table{border-collapse:collapse;width:100%} th,td{text-align:left;padding:6px 8px;border-bottom:1px solid #e5e7eb;vertical-align:top}
th{font-size:12px;font-weight:600;color:#59636e;cursor:pointer;user-select:none;white-space:nowrap;position:sticky;top:0;background:#fff}
th[data-dir=asc]::after{content:" \\25B2"} th[data-dir=desc]::after{content:" \\25BC"} td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
</style></head><body>
<h1>Awesome Formal Law</h1>
<p>{COUNT} entries: projects that formalise law, and the frameworks, tools, languages and data around them. Filter with the menus or by typing; click a column to sort. Stars, licences and Lean files as GitHub reports them on {CHECKED}. <a href="https://github.com/lexifina/awesome-formal-law">The list on GitHub</a></p>
<div class="f">
<label>Search<input id="q" type="search" placeholder="Project, place, subject…"></label>
<label>Kind<select id="k"></select></label>
<label>Region<select id="r"></select></label>
<label>Country<select id="x"></select></label>
<label>Formalism<select id="f"></select></label>
<label>Language or engine<select id="m"></select></label>
<button id="clear">Clear</button><span id="n"></span>
</div>
<table><thead><tr><th data-k="p">Project</th><th data-k="w">Where or kind</th><th data-k="c">Covers</th><th data-k="m">Method</th><th data-k="l">Licence</th><th data-k="s" data-num="1">★</th><th data-k="n" data-num="1">Lean files</th><th data-k="d">Created</th></tr></thead><tbody id="b"></tbody></table>
<script>
const D={DATA}, O={ORDER};
const $=id=>document.getElementById(id), b=$('b'), q=$('q'), ths=[...document.querySelectorAll('th')], F=['k','r','x','f','m'];
let sk='s',dir=-1;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const vals=(r,f)=>[].concat(r[f]).filter(Boolean);
F.forEach(f=>{const c={};D.forEach(r=>vals(r,f).forEach(v=>c[v]=(c[v]||0)+1));
  let ks=Object.keys(c);ks.sort(O[f]?(a,b)=>O[f].indexOf(a)-O[f].indexOf(b):f=='x'?(a,b)=>a.localeCompare(b):(a,b)=>c[b]-c[a]||a.localeCompare(b));
  $(f).innerHTML='<option value="">All</option>'+ks.map(v=>'<option value="'+esc(v)+'">'+esc(v)+' ('+c[v]+')</option>').join('')});
function sync(){const p=new URLSearchParams();F.forEach(f=>{if($(f).value)p.set(f,$(f).value)});if(q.value)p.set('q',q.value);
  history.replaceState(null,'',p.toString()?'?'+p:location.pathname)}
function draw(){
  const t=q.value.trim().toLowerCase();
  const rows=D.filter(r=>F.every(f=>!$(f).value||vals(r,f).includes($(f).value))&&(!t||[r.p,r.w,r.r,r.c,r.m.join(' '),r.f.join(' '),r.l].join(' ').toLowerCase().includes(t)));
  rows.sort((x,y)=>{let a=x[sk],c=y[sk];if(Array.isArray(a)){a=a.join(', ');c=c.join(', ')}if(a==null)a=-1;if(c==null)c=-1;if(typeof a=='string'){a=a.toLowerCase();c=c.toLowerCase()}return (a>c?1:a<c?-1:0)*dir});
  b.innerHTML=rows.map(r=>'<tr><td><a href="'+esc(r.u)+'">'+esc(r.p)+'</a></td><td>'+esc(r.w)+'</td><td>'+esc(r.c)+'</td><td>'+esc(r.m.join(', ')||'\u2013')+'</td><td>'+esc(r.l)+'</td><td class="n">'+r.s+'</td><td class="n">'+(r.n==null?'':r.n.toLocaleString('en')+(r.t?'+':''))+'</td><td class="n">'+esc(r.d)+'</td></tr>').join('');
  $('n').textContent=rows.length+' of '+D.length;
  ths.forEach(h=>h.dataset.dir=h.dataset.k==sk?(dir>0?'asc':'desc'):'');sync();
}
ths.forEach(h=>h.onclick=()=>{if(sk==h.dataset.k)dir=-dir;else{sk=h.dataset.k;dir=h.dataset.num?-1:1}draw()});
const P=new URLSearchParams(location.search);F.forEach(f=>{if(P.get(f))$(f).value=P.get(f);$(f).onchange=draw});q.value=P.get('q')||'';q.oninput=draw;
$('clear').onclick=()=>{F.forEach(f=>$(f).value='');q.value='';draw()};
draw();
</script></body></html>
"""


if __name__ == "__main__":
    main()
