"""Gera assets/stats.svg e assets/grid.svg com dados reais do GitHub.
Uso: GITHUB_TOKEN=... python tools/gen_stats.py [usuario]   (o GitHub Action roda isso todo dia)"""
import json, math, os, sys, urllib.request
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nerv import *

USER = sys.argv[1] if len(sys.argv) > 1 else "imnotokshinji"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

def api(path, body=None):
    url = path if path.startswith("http") else "https://api.github.com" + path
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "nerv-profile",
                                          **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def fetch():
    u = api(f"/users/{USER}")
    repos = [r for r in api(f"/users/{USER}/repos?per_page=100&type=owner") if not r["fork"]]
    langs = {}
    for r in repos:
        for k, v in api(r["languages_url"]).items():
            langs[k] = langs.get(k, 0) + v
    cal = None
    if TOKEN:
        q = """query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{
               totalContributions weeks{contributionDays{contributionCount date weekday}}}}}}"""
        cal = api("/graphql", {"query": q, "variables": {"l": USER}})["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return u, repos, langs, cal

def stats_svg(u, repos, langs, cal):
    W, H = 1000, 250
    s = open_svg(W, H, "Sync ratio — GitHub stats")
    s += title_bar(W, "同期率", "SYNC RATIO // ACTIVITY", "SOURCE:MAGI")
    created = datetime.fromisoformat(u["created_at"].replace("Z", "+00:00"))
    tiles = [("REPOSITORIES", u["public_repos"]), ("STARS", sum(r["stargazers_count"] for r in repos)),
             ("FOLLOWERS", u["followers"]), ("CONTRIB. 1Y", cal["totalContributions"] if cal else "—"),
             ("DAYS ACTIVE", (datetime.now(timezone.utc) - created).days)]
    for i, (k, v) in enumerate(tiles):
        x = 22 + i * 102
        s += f"""
  <path d="M{x} 70 L{x+86} 70 L{x+94} 78 L{x+94} 150 L{x} 150 Z" fill="{AMB}" fill-opacity=".05" stroke="{DAM}"/>
  <text x="{x+47}" y="122" class="serif wht" font-size="36" text-anchor="middle" filter="url(#glow)">{v}
    <animate attributeName="opacity" values="0;0;1;.3;1" keyTimes="0;{(.2+i*.25)/(.8+i*.25):.3f};{(.44+i*.25)/(.8+i*.25):.3f};{(.62+i*.25)/(.8+i*.25):.3f};1" dur="{.8+i*.25:.2f}s" fill="freeze"/></text>
  <text x="{x+47}" y="142" class="mono dim" font-size="9" text-anchor="middle">{k}</text>"""
    # language bars
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    s += f'\n  <text x="560" y="72" class="mono amb" font-size="11" font-weight="700">LANGUAGES // 言語</text>'
    for i, (name, b) in enumerate(top):
        y = 92 + i * 24; pct = b / total * 100; w = max(2, 300 * pct / 100)
        s += f"""
  <text x="560" y="{y+9}" class="mono amb" font-size="10">{esc(name[:16])}</text>
  <rect x="672" y="{y}" width="300" height="11" fill="none" stroke="{DAM}"/>
  <rect x="673" y="{y+1}" width="{w-2:.1f}" height="9" fill="{GRN if i == 0 else AMB}" fill-opacity="{1 - i*.15:.2f}">
    <animate attributeName="width" values="0;0;{w-2:.1f}" keyTimes="0;{(.4+i*.2)/(1.6+i*.2):.3f};1" dur="{1.6+i*.2:.1f}s" fill="freeze"/></rect>
  <text x="972" y="{y-2}" class="mono dim" font-size="8" text-anchor="end">{pct:.1f}%</text>"""
    if not top:
        s += f'\n  <text x="560" y="100" class="mono dim" font-size="10">NO DATA</text>'
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    s += f"""
  <line x1="22" y1="172" x2="530" y2="172" stroke="{DAM}"/>
  <text x="22" y="192" class="mono dim" font-size="10">LAST SYNC</text><text x="100" y="192" class="mono amb" font-size="10">{now}</text>
  <text x="22" y="210" class="mono dim" font-size="10">PILOT SINCE</text><text x="100" y="210" class="mono amb" font-size="10">{created:%Y-%m-%d}</text>
  <text x="22" y="228" class="jp grn" font-size="11">正常</text><text x="52" y="228" class="mono grn" font-size="10">HARMONICS NORMAL</text>"""
    s += close_svg(W, H, 5)
    return s

def grid_svg(cal):
    W, H = 1000, 250
    s = open_svg(W, H, "Tokyo-3 contribution grid")
    s += title_bar(W, "第3新東京市", "CONTRIBUTION GRID", f"TOTAL:{cal['totalContributions']}")
    r = 8.6; hw = math.sqrt(3) * r; x0, y0 = 70, 82
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    mx = max([d["contributionCount"] for d in days] + [1])
    levels = ["#2A1605", "#6B3A0A", "#B0600F", AMB]
    last_month = None
    for c, w in enumerate(cal["weeks"]):
        for d in w["contributionDays"]:
            row = d["weekday"]; n = d["contributionCount"]
            cx = x0 + c * (hw + 0.6) + (hw / 2 if row % 2 else 0); cy = y0 + row * (r * 1.5 + 1)
            pts = " ".join(f"{cx + r*math.cos(math.radians(60*k-30)):.1f},{cy + r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
            if n == 0:
                s += f'<polygon points="{pts}" fill="none" stroke="{DAM}" stroke-opacity=".5" stroke-width=".8"/>'
            else:
                lv = min(3, int(n / mx * 4)); s += f'<polygon points="{pts}" fill="{levels[lv]}" stroke="{AMB}" stroke-width=".8"/>'
        m = w["contributionDays"][0]["date"][5:7]
        if m != last_month:
            s += f'<text x="{x0 + c*(hw+.6) - 4:.1f}" y="{y0-16}" class="mono dim" font-size="9">{["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"][int(m)-1]}</text>'
            last_month = m
    # today blinking
    c = len(cal["weeks"]) - 1; d = cal["weeks"][-1]["contributionDays"][-1]; row = d["weekday"]
    cx = x0 + c * (hw + .6) + (hw / 2 if row % 2 else 0); cy = y0 + row * (r * 1.5 + 1)
    s += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="{GRN}" filter="url(#glow)"><animate attributeName="opacity" values="1;.1;1" dur="1s" repeatCount="indefinite"/></circle>'
    for i, lab in enumerate(["S", "M", "T", "W", "T", "F", "S"]):
        s += f'<text x="44" y="{y0 + i*(r*1.5+1) + 3:.1f}" class="mono dim" font-size="8">{lab}</text>'
    # scan beam
    gx1 = x0 + len(cal["weeks"]) * (hw + .6) + 6
    s += f"""
  <g><rect x="0" y="{y0-12}" width="3" height="{7*(r*1.5+1)+8:.0f}" fill="{GRN}" fill-opacity=".7" filter="url(#glow)"/>
     <rect x="-40" y="{y0-12}" width="40" height="{7*(r*1.5+1)+8:.0f}" fill="{GRN}" fill-opacity=".07"/>
     <animateTransform attributeName="transform" type="translate" values="{x0-12} 0;{gx1:.0f} 0" dur="5s" repeatCount="indefinite"/></g>
  <text x="70" y="{H-20}" class="mono dim" font-size="9">LESS</text>
  {''.join(f'<rect x="{102+i*16}" y="{H-29}" width="12" height="12" fill="{c}" stroke="{AMB if i else DAM}" stroke-width=".8"/>' for i, c in enumerate(["#000"] + levels))}
  <text x="{102+5*16+4}" y="{H-20}" class="mono dim" font-size="9">MORE</text>
  <text x="{W-24}" y="{H-20}" class="mono amb" font-size="9" text-anchor="end">SECTOR SCAN // 第3新東京市 // TOKYO-3</text>"""
    s += close_svg(W, H, 6)
    return s

if __name__ == "__main__":
    u, repos, langs, cal = fetch()
    open(os.path.join(OUT, "stats.svg"), "w", encoding="utf-8").write(stats_svg(u, repos, langs, cal)); print("stats.svg")
    if cal:
        open(os.path.join(OUT, "grid.svg"), "w", encoding="utf-8").write(grid_svg(cal)); print("grid.svg")
    else:
        print("sem token: grid.svg não gerado")
