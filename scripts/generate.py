#!/usr/bin/env python3
"""Self-hosted profile visuals. Pure stdlib, no third-party image services.
Static cards (hero, stack, social) are always rebuilt; stats + heatmap use the
GitHub GraphQL API when GITHUB_TOKEN is set, otherwise demo data."""
import json, os, random, datetime as dt, urllib.request
from html import escape

# ───────────── EDIT ME ─────────────
USER = os.environ.get("PROFILE_USER", "jagandevloper")
NAME = "JAGAN S"
ROLE = "Full-stack engineer  ·  Backend + AI/ML"
LOCATION = "Chennai, Tamil Nadu"
PHRASES = [
    "Hi! I'm jagandevloper",
    "Building useful things with AI",
    "Learning in public",
]
STACK = {
    "Languages": ["Python", "C", "C++", "JavaScript", "TypeScript", "HTML", "CSS"],
    "Frontend": ["React", "Tailwind CSS"],
    "Backend": ["FastAPI", "Node.js", "Express"],
    "AI / ML": ["LLM Systems", "LangChain", "Computer Vision", "MCP"],
    "Databases": ["PostgreSQL", "MySQL", "MongoDB", "Supabase"],
    "Tools & Cloud": ["Git", "GitHub", "Docker", "AWS", "Vercel", "VS Code"],
}
SOCIAL = [  # file key, label, hex colour
    ("github", "GitHub", "#e6edf3"),
    ("website", "Website", "#b026ff"),
    ("linkedin", "LinkedIn", "#0a66c2"),
    ("email", "Email", "#ea4335"),
]
# ───────────────────────────────────

TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
BG, CARD, BORDER, TEXT, MUTED, ACC, ACC2 = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e", "#b026ff", "#22d3ee"
MONO = "'Fira Code','JetBrains Mono',SFMono-Regular,Consolas,'Courier New',monospace"
SANS = "'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"

TECH_COLORS = {
    "Python": "#3776ab", "C": "#a8b9cc", "C++": "#00599c", "JavaScript": "#f7df1e", "TypeScript": "#3178c6",
    "HTML": "#e34f26", "CSS": "#1572b6", "React": "#61dafb", "Tailwind CSS": "#38bdf8", "FastAPI": "#05998b",
    "Node.js": "#5fa04e", "Express": "#c9d1d9", "PostgreSQL": "#4169e1", "MySQL": "#4479a1", "MongoDB": "#47a248",
    "Supabase": "#3ecf8e", "Git": "#f05032", "GitHub": "#c9d1d9", "Docker": "#2496ed", "AWS": "#ff9900",
    "Vercel": "#ffffff", "VS Code": "#007acc", "LLM Systems": "#b026ff", "LangChain": "#1c9c6b",
    "Computer Vision": "#ff6b9d", "MCP": "#d97757",
}

def write(name, body):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body)
    print("wrote", name)

def svg(w, h, inner, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<defs>{defs}</defs>{inner}</svg>')

def frame(w, h):
    return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>'

# ───────────── HERO ─────────────
def hero():
    w, h = 900, 280
    fs = 24
    cw = fs * 0.6
    T = 4.0 * len(PHRASES)
    typing = ""
    for i, p in enumerate(PHRASES):
        W = len(p) * cw
        s = i / len(PHRASES)
        pts = [(0.0, 0.0)] if i == 0 else [(0.0, 0.0), (s, 0.0)]
        pts += [(s + 0.09, W), (s + 0.24, W), (s + 0.30, 0.0), (1.0, 0.0)]
        kt = ";".join(f"{t:.3f}" for t, _ in pts)
        vw = ";".join(f"{v:.1f}" for _, v in pts)
        vx = ";".join(f"{60 + v:.1f}" for _, v in pts)
        typing += (
            f'<clipPath id="c{i}"><rect x="60" y="190" height="40" width="0">'
            f'<animate attributeName="width" values="{vw}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="60" y="218" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="{ACC2}" clip-path="url(#c{i})">{escape(p)}</text>'
            f'<rect y="195" width="3" height="30" fill="{ACC}"><animate attributeName="x" values="{vx}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/></rect>'
        )
    defs = (
        f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9b6ff"/><stop offset="0.5" stop-color="{ACC}"/><stop offset="1" stop-color="{ACC2}"/></linearGradient>'
        f'<radialGradient id="glow"><stop offset="0" stop-color="{ACC}" stop-opacity="0.55"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>'
        f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#30363d"/></pattern>'
    )
    inner = (
        frame(w, h)
        + f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#dots)" opacity="0.6"/>'
        + f'<circle cx="760" cy="110" r="170" fill="url(#glow)"><animate attributeName="r" values="160;190;160" dur="6s" repeatCount="indefinite"/></circle>'
        + f'<circle cx="34" cy="30" r="6" fill="#ff5f56"/><circle cx="54" cy="30" r="6" fill="#ffbd2e"/><circle cx="74" cy="30" r="6" fill="#27c93f"/>'
        + f'<text x="98" y="35" font-family="{MONO}" font-size="13" fill="{MUTED}">~/{escape(USER)}</text>'
        + f'<text x="60" y="118" font-family="{SANS}" font-size="72" font-weight="800" fill="url(#g)" letter-spacing="2">{escape(NAME)}</text>'
        + f'<text x="62" y="154" font-family="{SANS}" font-size="20" fill="{TEXT}">{escape(ROLE)}</text>'
        + f'<text x="62" y="176" font-family="{MONO}" font-size="13" fill="{MUTED}">{escape(LOCATION)}</text>'
        + typing
        + f'<rect x="60" y="250" width="780" height="2" rx="1" fill="url(#g)" opacity="0.7"/>'
    )
    write("hero.svg", svg(w, h, inner, defs))

# ───────────── STACK ─────────────
def stack():
    w, pad, lab, gap, ch = 900, 30, 150, 10, 30
    x_start, x_max = pad + lab, w - pad
    y, parts = 28, []
    for group, items in STACK.items():
        parts.append(f'<text x="{pad}" y="{y+20}" font-family="{MONO}" font-size="13" font-weight="700" fill="{MUTED}">{escape(group.upper())}</text>')
        x, row_y = x_start, y
        for it in items:
            cw = int(len(it) * 8.1 + 30)
            if x + cw > x_max:
                x, row_y = x_start, row_y + ch + gap
            c = TECH_COLORS.get(it, ACC)
            parts.append(
                f'<rect x="{x}" y="{row_y}" width="{cw}" height="{ch}" rx="8" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-opacity="0.55"/>'
                f'<circle cx="{x+14}" cy="{row_y+15}" r="4" fill="{c}"/>'
                f'<text x="{x+26}" y="{row_y+20}" font-family="{SANS}" font-size="13" font-weight="600" fill="{TEXT}">{escape(it)}</text>')
            x += cw + gap
        y = row_y + ch + 22
    h = y + 6
    write("stack.svg", svg(w, h, frame(w, h) + "".join(parts)))

# ───────────── SOCIAL ─────────────
def social():
    for key, label, c in SOCIAL:
        w, h = 150, 44
        inner = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="{CARD}" stroke="{c}" stroke-opacity="0.6" stroke-width="1.5"/>'
                 f'<circle cx="26" cy="22" r="6" fill="{c}"/>'
                 f'<text x="44" y="27" font-family="{SANS}" font-size="14" font-weight="600" fill="{TEXT}">{escape(label)}</text>')
        write(f"social-{key}.svg", svg(w, h, inner))

# ───────────── DATA ─────────────
QUERY = """query($login:String!){user(login:$login){followers{totalCount}
repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,first:100){totalCount nodes{stargazerCount
languages(first:5,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""

def fetch():
    if not TOKEN:
        return None
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "profile-gen"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)["data"]["user"]
    except Exception as e:
        print("GraphQL failed, using demo data:", e)
        return None

def load():
    u = fetch()
    if not u:
        rnd = random.Random(7)
        start = dt.date.today() - dt.timedelta(days=364)
        days = [(start + dt.timedelta(i), rnd.choice([0, 0, 0, 1, 2, 4])) for i in range(365)]
        return dict(total=63, repos=10, followers=3, stars=4, days=days,
                    langs={"Python": (50, "#3572A5"), "JavaScript": (30, "#f1e05a"), "HTML": (20, "#e34c26")}, demo=True)
    cal = u["contributionsCollection"]["contributionCalendar"]
    days = [(dt.date.fromisoformat(d["date"]), d["contributionCount"]) for wk in cal["weeks"] for d in wk["contributionDays"]]
    langs, stars = {}, 0
    for r in u["repositories"]["nodes"]:
        stars += r["stargazerCount"]
        for e in r["languages"]["edges"]:
            n = e["node"]
            s, _ = langs.get(n["name"], (0, n["color"] or "#8b949e"))
            langs[n["name"]] = (s + e["size"], n["color"] or "#8b949e")
    return dict(total=cal["totalContributions"], repos=u["repositories"]["totalCount"],
                followers=u["followers"]["totalCount"], stars=stars, days=days, langs=langs, demo=False)

def streaks(days):
    best = run = 0
    for _, c in days:
        run = run + 1 if c else 0
        best = max(best, run)
    cur = 0
    for idx in range(len(days) - 1, -1, -1):
        if days[idx][1]:
            cur += 1
        elif idx == len(days) - 1:
            continue  # today may not have contributions yet
        else:
            break
    return cur, best

# ───────────── STATS ─────────────
def stats(d):
    w, h = 900, 260
    cur, best = streaks(d["days"])
    tiles = [("Contributions", d["total"], "last 12 months"), ("Public repos", d["repos"], "original work"),
             ("Stars earned", d["stars"], "across repos"), ("Followers", d["followers"], "community"),
             ("Current streak", cur, "days"), ("Longest streak", best, "days")]
    parts = []
    for i, (lab, val, sub) in enumerate(tiles):
        x = 30 + i * 140
        parts.append(
            f'<rect x="{x}" y="28" width="130" height="92" rx="10" fill="{CARD}" stroke="{BORDER}"/>'
            f'<text x="{x+14}" y="68" font-family="{SANS}" font-size="32" font-weight="800" fill="{ACC}">{val}</text>'
            f'<text x="{x+14}" y="92" font-family="{SANS}" font-size="12" font-weight="600" fill="{TEXT}">{lab}</text>'
            f'<text x="{x+14}" y="108" font-family="{SANS}" font-size="11" fill="{MUTED}">{sub}</text>')
    langs = sorted(d["langs"].items(), key=lambda kv: -kv[1][0])[:6]
    tot = sum(v[0] for _, v in langs) or 1
    parts.append(f'<text x="30" y="154" font-family="{MONO}" font-size="12" font-weight="700" fill="{MUTED}">TOP LANGUAGES</text>')
    parts.append('<clipPath id="bar"><rect x="30" y="164" width="840" height="12" rx="6"/></clipPath><g clip-path="url(#bar)">')
    x = 30.0
    for n, (s, c) in langs:
        ww = 840 * s / tot
        parts.append(f'<rect x="{x:.1f}" y="164" width="{ww:.1f}" height="12" fill="{c}"/>')
        x += ww
    parts.append("</g>")
    lx = 30
    for n, (s, c) in langs:
        pct = f"{100*s/tot:.1f}%"
        parts.append(f'<circle cx="{lx+5}" cy="205" r="5" fill="{c}"/><text x="{lx+16}" y="209" font-family="{SANS}" font-size="12" fill="{TEXT}">{escape(n)} <tspan fill="{MUTED}">{pct}</tspan></text>')
        lx += 20 + int((len(n) + 6) * 7.2) + 14
    write("stats.svg", svg(w, h, frame(w, h) + "".join(parts)))

# ───────────── HEATMAP ─────────────
def heatmap(d):
    w, cell, gap, x0, y0 = 900, 12, 3, 58, 46
    days = d["days"]
    off = (days[0][0].weekday() + 1) % 7  # Sunday = 0
    mx = max((c for _, c in days), default=1) or 1
    pal = ["#1c2230", "#3b1a5c", "#6b21a8", "#9d2be0", ACC]
    def lvl(c):
        if c == 0:
            return 0
        if mx <= 1:
            return 4
        return min(4, 1 + int(3 * (c - 1) / (mx - 1) + 0.5))
    parts, last_m = [], -1
    for i, (day, c) in enumerate(days):
        col, row = (i + off) // 7, (i + off) % 7
        x, y = x0 + col * (cell + gap), y0 + row * (cell + gap)
        parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{pal[lvl(c)]}"><title>{c} on {day}</title></rect>')
        if day.month != last_m and row <= 1:
            parts.append(f'<text x="{x}" y="{y0-12}" font-family="{SANS}" font-size="11" fill="{MUTED}">{day.strftime("%b")}</text>')
            last_m = day.month
    for r, t in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'<text x="22" y="{y0 + r*(cell+gap) + 10}" font-family="{SANS}" font-size="10" fill="{MUTED}">{t}</text>')
    h = y0 + 7 * (cell + gap) + 40
    ly = h - 30
    parts.append(f'<text x="30" y="{ly+10}" font-family="{SANS}" font-size="12" fill="{TEXT}">{d["total"]} contributions in the last year</text>')
    parts.append(f'<text x="{w-250}" y="{ly+10}" font-family="{SANS}" font-size="11" fill="{MUTED}">Less</text>')
    for i, c in enumerate(pal):
        parts.append(f'<rect x="{w-215+i*17}" y="{ly}" width="12" height="12" rx="3" fill="{c}"/>')
    parts.append(f'<text x="{w-122}" y="{ly+10}" font-family="{SANS}" font-size="11" fill="{MUTED}">More</text>')
    write("heatmap.svg", svg(w, h, frame(w, h) + "".join(parts)))

if __name__ == "__main__":
    hero(); stack(); social()
    data = load()
    stats(data); heatmap(data)
    print("demo data used" if data["demo"] else "live data used")
