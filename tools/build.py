"""Rebuild the lists in README.md from registry.json, with stars and licences from GitHub (and GitLab).

    python tools/build.py            # fetch fresh counts, write data/stats.json and README.md
    python tools/build.py --offline  # reuse data/stats.json

A token is read from GITHUB_TOKEN, or from `gh auth token` when the GitHub CLI is signed in.
An entry has either `repo` (GitHub owner/name) or `url` (a project hosted elsewhere; GitLab URLs get counts too).
Only the text between the list markers in README.md is rewritten.
"""
import datetime, json, os, subprocess, sys, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "registry.json")
STATS = os.path.join(ROOT, "data", "stats.json")
README = os.path.join(ROOT, "README.md")
START, END = "<!-- list:start -->", "<!-- list:end -->"

REGIONS = ["Multi-jurisdiction", "Americas", "Europe", "Asia and Pacific"]
SECTIONS = [
    ("framework", "Frameworks and templates", "Lean libraries and templates for legal rules, not tied to one jurisdiction."),
    ("tool", "Tools", "Search, comparison, testing and analysis around formalisations."),
    ("approach", "Other languages and engines", "Rules as code outside Lean. Older and wider than the Lean projects; a selection, not a survey."),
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
    try:
        d = get(f"https://api.github.com/repos/{repo}",
                {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})})
    except urllib.error.HTTPError as e:
        return {"missing": True, "status": e.code}
    return {
        "full_name": d["full_name"], "stars": d["stargazers_count"], "forks": d["forks_count"],
        "license": (d.get("license") or {}).get("spdx_id"), "created": d["created_at"][:10],
        "pushed": d["pushed_at"][:10], "archived": d["archived"], "language": d.get("language"),
    }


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
    if not spdx:
        return "not detected"
    if spdx == "NOASSERTION":
        return "see repo"
    return spdx


def cell(s):
    return s.replace("|", "\\|")


def cells(e, s):
    covers = e["covers"] + (f" ({e['method']})" if e.get("method") else "")
    if e.get("repo"):
        name = s.get("full_name", e["repo"])
        link = f"[{name}](https://github.com/{name})"
    else:
        u = urllib.parse.urlparse(e["url"])
        name = s.get("full_name") or u.path.strip("/")
        link = f"[{name}]({e['url']}) ({ {'gitlab.com': 'GitLab'}.get(u.netloc, u.netloc) })"
    return [link, cell(covers), licence(s.get("license")), str(s.get("stars", ""))]


def table(entries, stats, first_col=None):
    """A Markdown table with aligned pipes, as remark-lint (and so awesome-lint) expects."""
    head = (["Where"] if first_col else []) + ["Project", "Covers", "Licence", "★"]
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
        stats = {}
        for e in reg:
            stats[key(e)] = fetch(e, tok)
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
    print(f"README.md: {len(live)} projects, {len(missing)} missing")


if __name__ == "__main__":
    main()
