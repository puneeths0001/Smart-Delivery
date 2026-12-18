import math, random, datetime as dt
import numpy as np, requests, streamlit as st, folium, qrcode, cv2
from PIL import Image, ImageDraw
from streamlit_folium import st_folium
import streamlit.components.v1 as components

st.set_page_config(page_title="Smart Delivery", page_icon="🛵", layout="wide", initial_sidebar_state="collapsed")

# ───────────────────────── Claymorphism styling ─────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stApp {font-family:'Inter',sans-serif; color:#14110f;}
.stApp {background:radial-gradient(900px 600px at 90% -5%, #d6e6ff, transparent 60%), radial-gradient(700px 500px at 0% 100%, #ffffff, transparent 70%), #eef3fb;}
footer, #MainMenu, [data-testid="stToolbarActions"], [data-testid="stMainMenu"], [data-testid="stDeployButton"], [data-testid="stHeaderActionElements"] {display:none !important;}
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {display:flex !important; visibility:visible !important; opacity:1 !important; z-index:999999;}
@media (min-width:769px){ [data-testid="stSidebarCollapseButton"] {display:none !important;} }
header {background:transparent;}
.block-container {padding-top:2rem; max-width:1200px;}
@keyframes up {from{opacity:0;transform:translateY(28px) scale(.97)}to{opacity:1;transform:none}}
@keyframes bob {0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes grow {from{transform:scaleY(.05)}to{transform:scaleY(1)}}
.clay {position:relative;border-radius:26px;padding:22px 26px;margin:7px 0;background:#fff;border:1px solid #dde6f3;box-shadow:0 10px 30px rgba(40,70,130,.08);
 animation:up .8s cubic-bezier(.2,.9,.3,1) both; transition:transform .45s cubic-bezier(.2,.9,.3,1), box-shadow .45s, border-color .45s;}
.clay:hover {transform:translateY(-8px) scale(1.02);border-color:#2563eb;box-shadow:0 24px 50px rgba(37,99,235,.22);}
.c0{background:linear-gradient(145deg,#fff6e0,#fff)} .c1{background:linear-gradient(145deg,#e9f5ff,#fff)}
.c2{background:linear-gradient(145deg,#ffe9e2,#fff)} .c3{background:linear-gradient(145deg,#e4eeff,#fff)}
.c4{background:linear-gradient(145deg,#e6f8ec,#fff)}
.eyebrow {color:#8a7f76;font-size:.75rem;letter-spacing:.22em;text-transform:uppercase;} .lbl {color:#7a6f66;font-size:.92rem;}
h1.hero {font-size:4rem;font-weight:800;line-height:1.02;margin:14px 0;color:#14110f;letter-spacing:-.03em;animation:up .9s both;}
h1.hero span {color:#2563eb;}
.college {font-size:1.5rem;font-weight:800;text-align:center;} .year {text-align:center;font-weight:700;color:#2563eb;}
.stat {font-size:2.2rem;font-weight:800;color:#14110f;line-height:1.1;}
.stats {display:flex;margin-top:26px;} .stats div {padding:0 26px;border-left:1px solid #ccd6e6;} .stats div:first-child {padding-left:0;border:0;}
.stats b {font-size:1.5rem;font-weight:800;display:block;}
.tile {width:46px;height:46px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.3rem;font-weight:800;color:#fff;
 background:linear-gradient(135deg,#60a5fa,#1d4ed8);margin-bottom:12px;box-shadow:0 8px 20px rgba(37,99,235,.4);}
.name {font-size:1.05rem;font-weight:700;}
.bars {display:flex;align-items:flex-end;gap:10px;height:120px;margin-top:14px;}
.bar {flex:1;border-radius:8px;background:linear-gradient(180deg,#60a5fa,#1d4ed8);transform-origin:bottom;animation:grow 1.1s cubic-bezier(.2,.9,.3,1) both;}
.sw {display:inline-block;width:42px;height:42px;border-radius:14px;margin:8px 8px 0 0;transition:transform .3s;border:1px solid #eee;} .sw:hover {transform:translateY(-6px) rotate(-6deg);}
.dot {display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:8px;vertical-align:middle;}
.art {animation:bob 6s ease-in-out infinite;filter:drop-shadow(0 30px 30px rgba(30,60,120,.25));}
section[data-testid="stSidebar"] {background:linear-gradient(180deg,#ffffff 0%,#eaf2ff 100%);border-right:1px solid #dde6f3;}
.brand {font-size:1.5rem;font-weight:800;margin:6px 0 24px 6px;letter-spacing:-.03em;} .brand span {color:#2563eb;}
section[data-testid="stSidebar"] div[role="radiogroup"] {gap:6px;}
section[data-testid="stSidebar"] div[role="radiogroup"] label {width:100%;padding:11px 18px;border-radius:999px;transition:background .3s, transform .3s;cursor:pointer;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {background:#dbe8ff;transform:translateX(6px);}
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {display:none;}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {font-weight:500;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {background:#14110f;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {color:#fff;font-weight:700;}
.stButton>button {border:0;border-radius:999px;padding:.55rem 1.6rem;color:#fff;font-weight:600;background:#14110f;transition:transform .3s, box-shadow .3s;}
.stButton>button:hover {transform:translateY(-3px) scale(1.04);color:#fff;box-shadow:0 12px 26px rgba(20,17,15,.3);}
[data-testid="stForm"] {background:#fff;border-radius:999px;padding:8px 12px;border:1px solid #dde6f3;box-shadow:0 14px 34px rgba(40,70,130,.12);}
[data-testid="stForm"] div[data-baseweb="select"]>div {background:transparent;border:0;box-shadow:none;}
[data-testid="stForm"] button {width:48px;height:48px;padding:0;border-radius:50%;background:#2563eb;font-size:1.3rem;box-shadow:0 10px 22px rgba(37,99,235,.45);}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.stApp {background:radial-gradient(900px 620px at 85% 8%, #dbe8ff, transparent 60%), radial-gradient(700px 500px at 0% 100%, #fff, transparent 70%), linear-gradient(120deg,#f3f7fd,#e6edf8 55%,#f5f8fd) !important;}
.stApp::before {content:"";position:fixed;inset:-30%;pointer-events:none;z-index:0;background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.55) 49%,transparent 57%);animation:sweep 16s ease-in-out infinite;}
@keyframes sweep {0%,100%{transform:translateX(-12%)}50%{transform:translateX(14%)}}
.block-container {position:relative;z-index:1;}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] {display:none !important;}
@keyframes rise {from{opacity:0;transform:translateY(38px);filter:blur(8px)}to{opacity:1;transform:none;filter:blur(0)}}
/* floating pill navigation */
.st-key-nav {position:sticky;top:12px;z-index:60;background:rgba(255,255,255,.92);backdrop-filter:blur(16px);border:1px solid #fff;border-radius:999px;padding:8px 14px 8px 28px;box-shadow:0 16px 44px rgba(40,70,130,.14);animation:rise .8s both;}
.nav-brand {font-weight:800;font-size:1.45rem;letter-spacing:-.04em;} .nav-brand span {color:#2563eb;}
.st-key-nav div[role="radiogroup"] {justify-content:center;gap:4px;flex-wrap:wrap;}
.st-key-nav div[role="radiogroup"] label {padding:6px 14px;border-radius:999px;cursor:pointer;position:relative;transition:transform .3s;}
.st-key-nav div[role="radiogroup"] label:hover {transform:translateY(-2px);}
.st-key-nav div[role="radiogroup"] label > div:first-child {display:none;}
.st-key-nav div[role="radiogroup"] label p {font-size:.9rem;font-weight:500;}
.st-key-nav div[role="radiogroup"] label::after {content:"";position:absolute;left:50%;bottom:0;width:0;height:3px;border-radius:3px;background:#2563eb;transition:width .35s,left .35s;}
.st-key-nav div[role="radiogroup"] label:hover::after, .st-key-nav div[role="radiogroup"] label:has(input:checked)::after {width:22px;left:calc(50% - 11px);}
.st-key-nav div[role="radiogroup"] label:has(input:checked) p {font-weight:700;}
.st-key-gs {display:flex;justify-content:flex-end;}
.st-key-gs button {background:#000 !important;padding:.55rem 1.5rem !important;}
.st-key-gs button p::after {content:"→";color:#2563eb;font-weight:800;margin-left:10px;display:inline-block;transition:transform .35s;}
.st-key-gs button:hover p::after {transform:translateX(6px);}
/* hero */
h1.hero {font-size:clamp(2.8rem,6vw,4.7rem);line-height:1;margin:16px 0 18px;}
h1.hero .ln {display:inline-block;animation:rise .9s cubic-bezier(.2,.9,.3,1) both;}
h1.hero .o {color:#2563eb;}
.eyebrow {animation:rise .8s .05s both;} .lead {animation:rise 1s .55s both;}
.stats {animation:rise 1s .9s both;}
.clay {animation-fill-mode:backwards;}
@supports (animation-timeline: view()) { .clay {animation:up linear both;animation-timeline:view();animation-range:entry 0% cover 28%;animation-fill-mode:backwards;} }
@media (prefers-reduced-motion: reduce){ *{animation-duration:.01s !important;transition-duration:.01s !important;} }
</style>
""", unsafe_allow_html=True)


st.markdown("""
<style>
:root {--bl:#2563eb; --rd:#ef4444; --gn:#22c55e; --yl:#f5b301; --vi:#8b5cf6;}
/* colourful page glow + rainbow strip on top */
.stApp {background:
 radial-gradient(700px 520px at 92% 2%, rgba(37,99,235,.26), transparent 62%),
 radial-gradient(620px 460px at 2% 18%, rgba(239,68,68,.16), transparent 62%),
 radial-gradient(640px 480px at 98% 98%, rgba(245,179,1,.22), transparent 62%),
 radial-gradient(640px 480px at 0% 100%, rgba(34,197,94,.22), transparent 62%),
 linear-gradient(120deg,#f3f7fd,#e9f0fa 55%,#f6f9fe) !important;}
.stApp::after {content:"";position:fixed;left:0;right:0;top:0;height:5px;z-index:999;pointer-events:none;
 background:linear-gradient(90deg,var(--bl),var(--rd),var(--yl),var(--gn),var(--bl));background-size:300% 100%;animation:strip 8s linear infinite;}
@keyframes strip {to{background-position:300% 0}}

/* hero headline: one colour per line */
h1.hero, h1.hero .ln, h1.hero .o {color:#14110f !important;}
.eyebrow {color:var(--gn) !important;font-weight:700;}
.stats div:nth-child(1) b {color:var(--bl);} .stats div:nth-child(2) b {color:var(--rd);} .stats div:nth-child(3) b {color:var(--gn);}
.stats div:nth-child(1) {border-color:var(--bl);} .stats div:nth-child(2) {border-color:var(--rd);} .stats div:nth-child(3) {border-color:var(--gn);}
.stMarkdown h2 {color:#14110f !important;-webkit-text-fill-color:#14110f;background:none;}
.stMarkdown h4 {color:#14110f !important;-webkit-text-fill-color:#14110f;background:none;}

/* nav tabs: every tab has its own colour */
.st-key-nav {border:2px solid transparent !important;background:linear-gradient(#fff,#fff) padding-box, linear-gradient(90deg,var(--bl),var(--rd),var(--yl),var(--gn)) border-box !important;}
.st-key-nav div[role="radiogroup"] label {padding:7px 20px;font-weight:700;}
.st-key-nav div[role="radiogroup"] label:nth-child(1) {background:rgba(37,99,235,.12);} .st-key-nav div[role="radiogroup"] label:nth-child(1) p {color:var(--bl);}
.st-key-nav div[role="radiogroup"] label:nth-child(2) {background:rgba(239,68,68,.12);} .st-key-nav div[role="radiogroup"] label:nth-child(2) p {color:var(--rd);}
.st-key-nav div[role="radiogroup"] label:nth-child(3) {background:rgba(34,197,94,.14);} .st-key-nav div[role="radiogroup"] label:nth-child(3) p {color:#16a34a;}
.st-key-nav div[role="radiogroup"] label::after {display:none;}
.st-key-nav div[role="radiogroup"] label:has(input:checked) p {color:#fff !important;}
.st-key-nav div[role="radiogroup"] label:nth-child(1):has(input:checked) {background:var(--bl);box-shadow:0 8px 20px rgba(37,99,235,.45);}
.st-key-nav div[role="radiogroup"] label:nth-child(2):has(input:checked) {background:var(--rd);box-shadow:0 8px 20px rgba(239,68,68,.45);}
.st-key-nav div[role="radiogroup"] label:nth-child(3):has(input:checked) {background:var(--gn);box-shadow:0 8px 20px rgba(34,197,94,.45);}
.nav-brand, .nav-brand span {color:#14110f;}

/* buttons */
.stButton>button {background:linear-gradient(120deg,var(--bl),var(--gn)) !important;box-shadow:0 10px 24px rgba(37,99,235,.35);}
.stButton>button:hover {box-shadow:0 16px 34px rgba(37,99,235,.5);}
.st-key-gs button {background:linear-gradient(120deg,var(--bl),var(--vi) 50%,var(--rd)) !important;background-size:200% 100% !important;animation:flowbg 5s ease infinite;}
.st-key-gs button p::after {color:#fff;}
@keyframes flowbg {0%,100%{background-position:0 0} 50%{background-position:100% 0}}
[data-testid="stForm"] button {background:linear-gradient(135deg,var(--bl),var(--vi)) !important;box-shadow:0 10px 22px rgba(37,99,235,.45) !important;}
[data-testid="stForm"] {border:2px solid transparent;background:linear-gradient(#fff,#fff) padding-box, linear-gradient(90deg,var(--bl),var(--rd),var(--yl),var(--gn)) border-box !important;}

/* cards: coloured top stripe + tinted background + coloured hover, per colour class */
.clay {border-top-width:5px;border-top-style:solid;}
.clay.c0 {background:linear-gradient(145deg,#fff1c2,#fff) !important;border-top-color:var(--yl);} .clay.c0:hover {border-color:var(--yl);box-shadow:0 24px 50px rgba(245,179,1,.35);}
.clay.c1 {background:linear-gradient(145deg,#d4e4ff,#fff) !important;border-top-color:var(--bl);} .clay.c1:hover {border-color:var(--bl);box-shadow:0 24px 50px rgba(37,99,235,.3);}
.clay.c2 {background:linear-gradient(145deg,#ffd9d9,#fff) !important;border-top-color:var(--rd);} .clay.c2:hover {border-color:var(--rd);box-shadow:0 24px 50px rgba(239,68,68,.3);}
.clay.c3 {background:linear-gradient(145deg,#e6dcff,#fff) !important;border-top-color:var(--vi);} .clay.c3:hover {border-color:var(--vi);box-shadow:0 24px 50px rgba(139,92,246,.3);}
.clay.c4 {background:linear-gradient(145deg,#cff5dc,#fff) !important;border-top-color:var(--gn);} .clay.c4:hover {border-color:var(--gn);box-shadow:0 24px 50px rgba(34,197,94,.3);}
.clay.white {border-top-color:var(--bl);}
.c0 .tile {background:linear-gradient(135deg,#ffd24a,#f5a300);box-shadow:0 8px 20px rgba(245,179,1,.5);}
.c1 .tile {background:linear-gradient(135deg,#60a5fa,#1d4ed8);box-shadow:0 8px 20px rgba(37,99,235,.5);}
.c2 .tile {background:linear-gradient(135deg,#ff7a7a,#dc2626);box-shadow:0 8px 20px rgba(239,68,68,.5);}
.c3 .tile {background:linear-gradient(135deg,#a78bfa,#6d28d9);box-shadow:0 8px 20px rgba(139,92,246,.5);}
.c4 .tile {background:linear-gradient(135deg,#4ade80,#16a34a);box-shadow:0 8px 20px rgba(34,197,94,.5);}
.name {color:#14110f;}
.college {color:#14110f;}
.year {color:#16a34a !important;}
.sw:nth-child(odd) {box-shadow:0 8px 16px rgba(0,0,0,.14);}
</style>
""", unsafe_allow_html=True)

def card(html, cls="white", delay=0):
    st.markdown(f'<div class="clay {cls}" style="animation-delay:{delay}s">{html}</div>', unsafe_allow_html=True)

# ───────────────────────── Math helpers ─────────────────────────
def hav(a, b):
    """Haversine great-circle distance in km between (lat, lon) points."""
    R = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dphi, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def rush(h):
    """Rush-hour intensity: two Gaussian peaks at 9:00 and 18:00 over a 0.25 base."""
    return min(1.0, 0.25 + math.exp(-(h - 9) ** 2 / 4.5) + math.exp(-(h - 18) ** 2 / 4.5))

def congestion(lat, lon, bucket, h):
    """Deterministic pseudo-random congestion c in [0,1] per ~110 m road cell, scaled by rush(h)."""
    x = math.sin(round(lat, 3) * 127.1 + round(lon, 3) * 311.7 + bucket * 17.3) * 43758.5453
    return min(1.0, (x - math.floor(x)) * rush(h) * 1.45)

V0 = 35.0  # free-flow urban speed km/h
def seg_time_h(d_km, c):
    return d_km / (V0 * (1 - 0.75 * c))  # speed drops linearly with congestion

def segments(coords, bucket, h, step=6):
    out = []
    for i in range(0, len(coords) - 1, step):
        s = coords[i:i + step + 1]
        mid = s[len(s) // 2]
        d = sum(hav(s[j], s[j + 1]) for j in range(len(s) - 1))
        out.append((s, congestion(mid[0], mid[1], bucket, h), d))
    return out

def tsp(M):
    """Nearest-neighbour start + 2-opt improvement (open path starting at node 0)."""
    n = len(M); order = [0]; left = set(range(1, n))
    while left:
        j = min(left, key=lambda k: M[order[-1]][k]); order.append(j); left.remove(j)
    cost = lambda o: sum(M[o[i]][o[i + 1]] for i in range(len(o) - 1))
    better = True
    while better:
        better = False
        for i in range(1, n - 1):
            for k in range(i + 1, n):
                new = order[:i] + order[i:k + 1][::-1] + order[k + 1:]
                if cost(new) < cost(order) - 1e-9:
                    order, better = new, True
    return order

def lev(a, b):
    """Levenshtein edit distance (dynamic programming)."""
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

# ───────────────────────── Routing (OSRM + fallback) ─────────────────────────
OSRM = "https://router.project-osrm.org"
def _fmt(pts): return ";".join(f"{lo},{la}" for la, lo in pts)

def _osrm(pts, alts="false"):
    r = requests.get(f"{OSRM}/route/v1/driving/{_fmt(pts)}",
                     params=dict(overview="full", geometries="geojson", alternatives=alts), timeout=8).json()
    return [[(la, lo) for lo, la in rt["geometry"]["coordinates"]] for rt in r["routes"]]

def _overlap(r1, r2):
    """Share of road points two routes have in common (0 = totally different roads)."""
    s1, s2 = {(round(a, 4), round(b, 4)) for a, b in r1}, {(round(a, 4), round(b, 4)) for a, b in r2}
    return len(s1 & s2) / max(1, min(len(s1), len(s2)))

def _via(a, b, side):
    """Point beside the middle of a->b (perpendicular offset) used to force a different road."""
    return ((a[0] + b[0]) / 2 - (b[1] - a[1]) * .2 * side, (a[1] + b[1]) / 2 + (b[0] - a[0]) * .2 * side)

@st.cache_data(ttl=600, show_spinner=False)
def leg_routes(a, b):
    """Up to 3 genuinely different road routes between two points."""
    try:
        cands = []
        try: cands = _osrm([a, b], "3")
        except Exception: pass
        if not cands: cands = _osrm([a, b])
        for side in (1, -1):                      # OSRM often returns 1 route -> force detours via a side waypoint
            if len(cands) >= 3: break
            try:
                for rt in _osrm([a, _via(a, b, side), b]):
                    if all(_overlap(rt, c) < .75 for c in cands): cands.append(rt)
            except Exception: pass
        return cands[:3]
    except Exception:  # offline fallback: straight line
        return [[(a[0] + (b[0] - a[0]) * t / 20, a[1] + (b[1] - a[1]) * t / 20) for t in range(21)]]

@st.cache_data(ttl=600, show_spinner=False)
def get_routes(pts):
    """Full-trip alternatives: route j takes the j-th alternative on every leg (works for multi-drop too)."""
    legs = [leg_routes(a, b) for a, b in zip(pts, pts[1:])]
    return [[p for l in legs for p in l[min(j, len(l) - 1)]] for j in range(max(len(l) for l in legs))]

@st.cache_data(ttl=600, show_spinner=False)
def get_matrix(pts):
    try:
        r = requests.get(f"{OSRM}/table/v1/driving/{_fmt(pts)}", params=dict(annotations="duration"), timeout=8).json()
        return [[x / 3600 for x in row] for row in r["durations"]]
    except Exception:
        return [[hav(a, b) * 1.35 / V0 for b in pts] for a in pts]

PLACES = {"Majestic (Warehouse)": (12.9767, 77.5713), "Indiranagar": (12.9784, 77.6408),
          "Koramangala": (12.9352, 77.6245), "Jayanagar": (12.9308, 77.5838),
          "Malleshwaram": (13.0035, 77.5646), "Whitefield": (12.9698, 77.7500),
          "HSR Layout": (12.9116, 77.6474), "Rajajinagar": (12.9910, 77.5520),
          "Hebbal": (13.0358, 77.5970), "Electronic City": (12.8452, 77.6602)}

COL = lambda c: "#ef4444" if c > 0.6 else ("#f5b301" if c > 0.3 else "#22c55e")

# ───────────────────────── Pages ─────────────────────────
ART = """<svg class="art" viewBox="0 0 520 420" xmlns="http://www.w3.org/2000/svg">
<polygon points="20,310 260,410 505,290 270,190" fill="#fff" stroke="#dbe4f2"/>
<polygon points="95,300 270,372 470,276 300,206" fill="#37302b"/>
<polyline points="95,300 270,372 470,276" fill="none" stroke="#3b82f6" stroke-width="4"/>
<polygon points="300,70 405,18 405,140 300,195" fill="#3b82f6"/>
<polygon points="115,120 115,250 235,308 235,178" fill="#fff"/>
<polygon points="235,178 235,308 360,246 360,116" fill="#efe9e3"/>
<polygon points="115,120 235,178 360,116 240,58" fill="#fbf9f6"/>
<polygon points="140,190 140,252 190,276 190,214" fill="#3b82f6"/>
<text transform="translate(249,211) skewY(-26.5)" font-family="Inter,sans-serif" font-weight="800" font-size="15" fill="#14110f">Smart<tspan fill="#2563eb"> Delivery</tspan></text>
<polygon points="150,236 150,262 175,274 175,248" fill="#d9a566"/><polygon points="150,236 175,248 200,236 175,224" fill="#ecc189"/>
<polygon points="320,286 320,330 395,364 395,320" fill="#fff"/><polygon points="395,320 395,364 440,342 440,298" fill="#f1ece6"/>
<polygon points="320,286 395,320 440,298 365,264" fill="#fff"/><polygon points="395,322 440,300 440,314 395,336" fill="#3b82f6"/>
<polygon points="400,326 436,308 436,330 400,348" fill="#2a2523"/>
<circle cx="345" cy="338" r="10" fill="#14110f"/><circle cx="420" cy="354" r="10" fill="#14110f"/>
<polygon points="400,330 400,370 440,390 440,350" fill="#d9a566"/><polygon points="440,350 440,390 478,372 478,332" fill="#c4914f"/><polygon points="400,330 440,350 478,332 438,312" fill="#ecc189"/>
<circle cx="60" cy="230" r="34" fill="#6e9a5b"/><circle cx="82" cy="215" r="26" fill="#7fae6a"/><rect x="42" y="258" width="44" height="22" rx="4" fill="#fff"/>
<circle cx="462" cy="150" r="30" fill="#6e9a5b"/><rect x="446" y="176" width="34" height="20" rx="4" fill="#fff"/>
</svg>"""

SCENE_HTML = r"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;height:100%;background:transparent;overflow:hidden}
#c{position:absolute;inset:0;width:100%;height:100%;animation:in 1.2s ease both;
-webkit-mask-image:radial-gradient(ellipse 78% 76% at 52% 52%,#000 62%,transparent 100%);mask-image:radial-gradient(ellipse 78% 76% at 52% 52%,#000 62%,transparent 100%)}
@keyframes in{from{opacity:0}to{opacity:1}}
.fb{display:none;position:absolute;inset:0;align-items:center;justify-content:center;color:#777;font-family:sans-serif}
</style></head><body><canvas id="c"></canvas><div class="fb" id="fb">3D preview needs WebGL</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
function startScene(THREE, canvas, opts){
  opts = opts || {};
  var reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches), SP = reduce ? 0.35 : 1;
  var renderer = new (opts.Renderer || THREE.WebGLRenderer)({canvas: canvas, antialias: true, alpha: true});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  var scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(28, 1.3, 0.1, 150), root = new THREE.Group(); scene.add(root);
  scene.add(new THREE.HemisphereLight(0xeaf2ff, 0xb0c3d9, 0.95));
  var sun = new THREE.DirectionalLight(0xeef4ff, 0.95); sun.position.set(-8, 12, 5); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.camera.left = -14; sun.shadow.camera.right = 14; sun.shadow.camera.top = 14; sun.shadow.camera.bottom = -14;
  sun.shadow.camera.near = 1; sun.shadow.camera.far = 45; sun.shadow.bias = -0.0004; sun.shadow.radius = 4; scene.add(sun);
  var spill = new THREE.PointLight(0x3b82f6, 0.9, 7); spill.position.set(-1.4, 1.4, 1.6); scene.add(spill);

  function M(c, o){ var p = {color: c, roughness: 0.55, metalness: 0.02}; if (o) for (var k in o) p[k] = o[k]; return new THREE.MeshStandardMaterial(p); }
  function put(m, x, y, z, par){ m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; (par || root).add(m); return m; }
  function box(w, h, d, mat, x, y, z, par){ return put(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat), x, y, z, par); }
  function rbox(w, h, d, r, b, mat){
    var W = w - 2 * b, H = h - 2 * b, s = new THREE.Shape(), x = -W / 2, y = -H / 2; r = Math.min(r, W / 2 - 0.01, H / 2 - 0.01);
    s.moveTo(x + r, y); s.lineTo(x + W - r, y); s.absarc(x + W - r, y + r, r, -Math.PI / 2, 0, false); s.lineTo(x + W, y + H - r);
    s.absarc(x + W - r, y + H - r, r, 0, Math.PI / 2, false); s.lineTo(x + r, y + H); s.absarc(x + r, y + H - r, r, Math.PI / 2, Math.PI, false);
    s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5, false);
    var D = Math.max(0.02, d - 2 * b), g = new THREE.ExtrudeGeometry(s, {depth: D, bevelEnabled: true, bevelThickness: b, bevelSize: b, bevelSegments: 3, curveSegments: 10});
    g.translate(0, 0, -D / 2); var m = new THREE.Mesh(g, mat); m.castShadow = true; m.receiveShadow = true; return m;
  }
  function tex(w, h, fn){ var c = document.createElement('canvas'); c.width = w; c.height = h; var g = c.getContext('2d'); fn(g, w, h); var t = new THREE.CanvasTexture(c); t.anisotropy = 4; return t; }
  function decal(w, h, t, x, y, z, ry, par){ var m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({map: t, transparent: true})); m.position.set(x, y, z); m.rotation.y = ry || 0; (par || root).add(m); return m; }
  var FONT = 'Inter, Helvetica, Arial, sans-serif';
  function logo(color){ return tex(512, 256, function(g, w, h){ g.fillStyle = color; g.font = '800 150px ' + FONT; g.textBaseline = 'middle'; g.fillText('smart', 24, 128); var m = g.measureText ? g.measureText('smart').width : 360; g.fillStyle = '#2563eb'; g.beginPath(); g.arc(24 + m + 26, 168, 18, 0, 6.3); g.fill(); }); }
  function words(lines, color, size, align){ return tex(512, 256, function(g, w, h){ g.fillStyle = color; g.font = '500 ' + size + 'px ' + FONT; g.textAlign = align || 'left'; g.textBaseline = 'middle';
    lines.forEach(function(l, i){ g.fillText(l, align === 'center' ? w / 2 : 30, h / 2 + (i - (lines.length - 1) / 2) * size * 1.3); }); }); }
  function stripes(vertical){ var t = tex(64, 64, function(g, w, h){ g.fillStyle = '#3b3e44'; g.fillRect(0, 0, w, h); g.fillStyle = '#2a2c30'; if (vertical) g.fillRect(0, 0, 10, h); else g.fillRect(0, 0, w, 10); }); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }
  function ease(x){ x = Math.max(0, Math.min(1, x)); var c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }

  var WH = M(0xf7f4f0), OR = M(0x3b82f6, {emissive: 0x1d4ed8, emissiveIntensity: 0.55}), RD = M(0xef4444, {emissive: 0xb91c1c, emissiveIntensity: 0.45}), GR = M(0x22c55e, {emissive: 0x15803d, emissiveIntensity: 0.45}), YL = M(0xfacc15, {emissive: 0xca8a04, emissiveIntensity: 0.4}), pops = [];
  function pop(o, delay, y){ o.userData.pd = delay; o.userData.py = !!y; pops.push(o); o.scale.set(y ? 1 : 0.001, 0.001, y ? 1 : 0.001); return o; }

  // platform
  var slab = rbox(15, 12, 0.5, 0.9, 0.12, M(0xf4f7fa)); slab.rotation.x = -Math.PI / 2; put(slab, 1, -0.25, 0.3); slab.castShadow = false;
  var slab2 = rbox(15.6, 12.6, 0.4, 1, 0.1, M(0xdbe2e9)); slab2.rotation.x = -Math.PI / 2; put(slab2, 1, -0.7, 0.3);
  box(15.05, 0.06, 0.06, YL, 1, -0.12, 6.33); box(0.06, 0.06, 12.05, GR, 8.53, -0.12, 0.3);

  // warehouse
  var wh = new THREE.Group(); wh.position.set(-2.2, 0, -1.8); root.add(wh); pop(wh, 0.2, true);
  var body = rbox(5.4, 3.4, 3.6, 0.5, 0.14, WH); put(body, 0, 1.7, 0, wh);
  box(2.4, 0.1, 1.5, M(0xe2ddd8), 0, 3.42, 0, wh);
  decal(1.9, 0.95, logo('#111'), -1.2, 2.55, 1.83, 0, wh);
  decal(2.0, 1.0, words(['Moves', 'What', 'Matters'], '#8d8b88', 40), 2.72, 1.9, 0.5, Math.PI / 2, wh);
  var frame = rbox(2.2, 2.55, 0.5, 0.2, 0.06, M(0xffffff)); put(frame, 0.8, 1.27, 1.82, wh);
  var door = box(1.8, 2.2, 0.2, OR, 0.8, 1.15, 2.05, wh);
  for (var i = 0; i < 7; i++) box(1.8, 0.035, 0.06, M(0x1e4fc2), 0.8, 0.35 + i * 0.3, 2.17, wh);
  box(0.62, 0.5, 0.56, M(0xc9985a), 0.35, 0.28, 2.0, wh); box(0.55, 0.45, 0.5, M(0xd8a96a), 1.15, 0.26, 2.05, wh);

  // orange tall panel
  var panel = new THREE.Group(); panel.position.set(0.95, 0, -1.6); root.add(panel); pop(panel, 0.5, true);
  box(0.22, 3.7, 2.5, RD, 0, 1.85, 0, panel); decal(2.2, 1.1, words(['Packages', 'People', 'Possibilities'], '#fff', 34), 0.12, 2.2, 0, Math.PI / 2, panel);

  // conveyor: A along +z at x=-1.4 (from the door), B along +x at z=3.2 (to the van)
  var DARK = M(0x34363a), RAIL = M(0xffffff);
  box(1.1, 0.3, 3.5, DARK, -1.4, 0.15, 1.75); box(5.9, 0.3, 1.1, DARK, 1.55, 0.15, 3.2);
  box(0.07, 0.18, 3.5, RAIL, -0.9, 0.34, 1.75); box(0.07, 0.18, 3.5, RAIL, -1.9, 0.34, 1.75);
  box(5.9, 0.18, 0.07, RAIL, 1.55, 0.34, 2.7); box(5.9, 0.18, 0.07, RAIL, 1.55, 0.34, 3.7);
  box(0.05, 0.05, 3.5, YL, -0.86, 0.45, 1.75); box(5.9, 0.05, 0.05, GR, 1.55, 0.45, 3.74);
  var tA = stripes(false), tB = stripes(true); tA.repeat.set(1, 7); tB.repeat.set(12, 1);
  var pA = new THREE.Mesh(new THREE.PlaneGeometry(0.96, 3.5), new THREE.MeshStandardMaterial({map: tA, roughness: 0.8})); pA.rotation.x = -Math.PI / 2; pA.position.set(-1.4, 0.305, 1.75); pA.receiveShadow = true; root.add(pA);
  var pB = new THREE.Mesh(new THREE.PlaneGeometry(5.9, 0.96), new THREE.MeshStandardMaterial({map: tB, roughness: 0.8})); pB.rotation.x = -Math.PI / 2; pB.position.set(1.55, 0.305, 3.2); pB.receiveShadow = true; root.add(pB);
  var ag = new THREE.Shape(); ag.moveTo(0, 0.16); ag.lineTo(0.2, 0.16); ag.lineTo(0.2, 0.3); ag.lineTo(0.46, 0); ag.lineTo(0.2, -0.3); ag.lineTo(0.2, -0.16); ag.lineTo(0, -0.16); ag.lineTo(0, 0.16);
  var arrows = [];
  for (var a = 0; a < 3; a++){ var ar = new THREE.Mesh(new THREE.ExtrudeGeometry(ag, {depth: 0.04, bevelEnabled: false}), new THREE.MeshBasicMaterial({color: 0x3b82f6, transparent: true})); ar.geometry.rotateX(-Math.PI / 2); ar.rotation.y = -Math.PI / 2; ar.position.set(-1.4, 0.34, 0.9 + a * 0.8); root.add(ar); arrows.push(ar); }

  // parcels riding the belt
  var PATH = [[-1.4, 0.35], [-1.4, 3.2], [4.2, 3.2]], SEG = [2.85, 5.6], LEN = 8.45, parcels = [], cols = [0xc9985a, 0xd8a96a, 0xbf8f50];
  for (var p = 0; p < 4; p++){
    var sc = 0.85 + (p % 3) * 0.12, g = new THREE.Group(), pm = box(0.62 * sc, 0.46 * sc, 0.56 * sc, M(cols[p % 3]), 0, 0, 0, g);
    box(0.13 * sc, 0.47 * sc, 0.575 * sc, M(0xe9cf9c), 0, 0, 0, g); box(0.2 * sc, 0.002 + 0.2 * sc, 0.01, M(0xffffff), 0.12 * sc, 0.0, 0.29 * sc, g);
    g.userData = {u: p * 2.1, h: 0.46 * sc}; root.add(g); parcels.push(g);
  }

  // van (front = +x)
  var van = new THREE.Group(); root.add(van);
  var cargo = rbox(2.3, 1.5, 1.3, 0.2, 0.08, WH); put(cargo, -0.35, 1.1, 0, van);
  var cab = rbox(1.05, 1.05, 1.3, 0.24, 0.07, WH); put(cab, 1.2, 0.95, 0, van);
  var glass = M(0x1b1e24, {roughness: 0.15, metalness: 0.4});
  box(0.05, 0.5, 1.05, glass, 1.72, 1.2, 0, van); box(0.6, 0.38, 0.03, glass, 1.15, 1.25, 0.66, van); box(0.6, 0.38, 0.03, glass, 1.15, 1.25, -0.66, van);
  box(0.12, 0.2, 1.25, M(0x25272b), 1.75, 0.55, 0, van); box(0.04, 0.5, 1.2, YL, -1.52, 1.1, 0, van);
  var vl = logo('#111'); decal(1.7, 0.85, vl, -0.35, 1.1, 0.67, 0, van); decal(1.7, 0.85, vl, -0.35, 1.1, -0.67, Math.PI, van);
  var wheels = [];
  [[-0.9, 0.64], [-0.9, -0.64], [1.15, 0.64], [1.15, -0.64]].forEach(function(q){ var w = new THREE.Mesh(new THREE.CylinderGeometry(0.37, 0.37, 0.3, 20), M(0x1c1d20)); w.rotation.x = Math.PI / 2; w.position.set(q[0], 0.37, q[1]); w.castShadow = true; van.add(w);
    var hub = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.32, 14), M(0xf0f0f0)); hub.rotation.x = Math.PI / 2; hub.position.copy(w.position); van.add(hub); wheels.push(w, hub); });
  var glowT = tex(64, 64, function(g){ var r = g.createRadialGradient(32, 32, 0, 32, 32, 32); r.addColorStop(0, 'rgba(255,240,200,1)'); r.addColorStop(1, 'rgba(255,200,120,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); });
  [0.4, -0.4].forEach(function(z){ var s = new THREE.Sprite(new THREE.SpriteMaterial({map: glowT, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false})); s.scale.set(1.1, 1.1, 1); s.position.set(1.85, 0.75, z); van.add(s); box(0.05, 0.16, 0.26, M(0xffffff, {emissive: 0xffffff, emissiveIntensity: 1}), 1.76, 0.75, z, van); });
  var ring = new THREE.Mesh(new THREE.RingGeometry(1.2, 1.35, 40), new THREE.MeshBasicMaterial({color: 0x3b82f6, transparent: true, opacity: 0, side: THREE.DoubleSide})); ring.rotation.x = -Math.PI / 2; ring.position.set(5.65, 0.03, 3.2); root.add(ring);

  // trees in planters
  var trees = [], gr = [0x5f9f4a, 0x4f9142, 0x6fae56];
  function planter(x, z, s){ var g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); root.add(g); pop(g, 0.9 + Math.abs(x) * 0.05);
    var pl = rbox(1.2, 0.8, 1.2, 0.15, 0.06, WH); put(pl, 0, 0.4, 0, g); box(0.1, 0.8, 0.1, M(0x6b4f33), 0, 1.0, 0, g);
    var cn = new THREE.Group(); g.add(cn); trees.push(cn);
    [[0, 1.75, 0, 0.62], [0.35, 1.35, 0.15, 0.45], [-0.35, 1.45, -0.1, 0.5]].forEach(function(c, i){ var m = new THREE.Mesh(new THREE.IcosahedronGeometry(c[3], 1), M(gr[i])); m.position.set(c[0], c[1], c[2]); m.castShadow = true; cn.add(m); }); }
  planter(-5.2, -3.6, 1.15); planter(3.6, -2.7, 1.0); planter(3.5, 1.2, 0.8); planter(-6.0, 3.6, 0.9);

  // signpost
  var sign = new THREE.Group(); sign.position.set(6.8, 0, -0.6); root.add(sign); pop(sign, 1.2, true);
  box(0.12, 3.4, 0.12, M(0xb9b4ae), 0, 1.7, 0, sign); var boards = [];
  ['Faster', 'Safer', 'Closer'].forEach(function(t, i){ var bg = new THREE.Group(); bg.position.set(0, 2.95 - i * 0.62, 0); sign.add(bg);
    var b = rbox(1.7, 0.5, 0.18, 0.14, 0.05, WH); put(b, 0.5, 0, 0, bg);
    decal(1.4, 0.4, tex(256, 64, function(g){ g.fillStyle = '#444'; g.font = '600 38px ' + FONT; g.textBaseline = 'middle'; g.fillText(t, 20, 34); }), 0.45, 0, 0.1, 0, bg); boards.push(bg); });

  // "More Than Delivery" slab
  var ms = rbox(4.6, 2.0, 0.4, 0.3, 0.1, WH); ms.rotation.x = -Math.PI / 2; put(ms, -2.4, 0.2, 5.0); pop(ms, 1.4);
  var mt = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 1.2), new THREE.MeshBasicMaterial({map: tex(512, 170, function(g){ g.fillStyle = '#8d8b88'; g.font = '500 54px ' + FONT; g.textBaseline = 'middle'; g.fillText('More Than Delivery', 14, 70); g.fillStyle = '#2563eb'; g.fillRect(16, 128, 56, 7); }), transparent: true}));
  mt.rotation.x = -Math.PI / 2; mt.rotation.z = 0.0; mt.position.set(-2.4, 0.43, 5.0); root.add(mt);

  // dust motes
  var N = 70, pos = new Float32Array(N * 3); for (var d = 0; d < N; d++){ pos[d * 3] = -7 + Math.random() * 16; pos[d * 3 + 1] = Math.random() * 6; pos[d * 3 + 2] = -5 + Math.random() * 11; }
  var pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  var motes = new THREE.Points(pg, new THREE.PointsMaterial({color: 0xffffff, size: 0.09, transparent: true, opacity: 0.8, depthWrite: false})); scene.add(motes);

  var px = 0, py = 0, cx = 0, cy = 0, aspect = 1.3, T = new THREE.Vector3(1.2, 1.1, 0.6);
  function resize(){ var w = canvas.clientWidth || 900, h = canvas.clientHeight || 600; renderer.setSize(w, h, false); aspect = w / h; cam.aspect = aspect; cam.updateProjectionMatrix(); }
  resize();
  if (window.addEventListener){ window.addEventListener('resize', resize); window.addEventListener('pointermove', function(e){ px = e.clientX / window.innerWidth - 0.5; py = e.clientY / window.innerHeight - 0.5; }); }

  var prevT = 0;
  function tick(t){
    var dt = Math.min(0.1, Math.max(0, t - prevT)); prevT = t; var s = t * SP; cx += (px - cx) * 0.05; cy += (py - cy) * 0.05;
    pops.forEach(function(o){ var k = ease((t - o.userData.pd) / 0.9); if (t < o.userData.pd) k = 0.001; if (o.userData.py) o.scale.set(1, Math.max(0.001, k), 1); else o.scale.setScalar(Math.max(0.001, k)); });
    var intro = 1 - Math.pow(1 - Math.min(1, t / 2.2), 3), d = Math.max(20, Math.min(46, 20.5 / (0.4986 * aspect))) * (1 + 0.35 * (1 - intro));
    var az = Math.PI / 4 + (reduce ? 0 : Math.sin(s * 0.25) * 0.13) + cx * 0.38 - (1 - intro) * 0.5, el = 0.6 - cy * 0.14, ce = Math.cos(el);
    cam.position.set(T.x + d * ce * Math.sin(az), T.y + d * Math.sin(el), T.z + d * ce * Math.cos(az)); cam.lookAt(T);
    tA.offset.y += 1.4 * dt * SP; tB.offset.x -= 1.42 * dt * SP;
    arrows.forEach(function(a, i){ a.material.opacity = 0.35 + 0.65 * Math.max(0, Math.sin(s * 4 - i * 1.1)); });
    spill.intensity = 0.8 + Math.sin(s * 3) * 0.12;
    parcels.forEach(function(g){ var u = g.userData; u.u += 0.7 * dt * SP; if (u.u > LEN + 0.2) u.u = -0.3;
      var q = u.u, x, z; if (q < SEG[0]){ x = -1.4; z = 0.35 + q; } else { x = -1.4 + (q - SEG[0]); z = 3.2; }
      var k = Math.max(0.001, Math.min(1, (q + 0.3) / 0.6)) * (q > LEN - 0.7 ? Math.max(0.001, (LEN - q) / 0.7) : 1);
      g.position.set(x, 0.3 + u.h / 2 * k + (q > LEN - 0.7 ? 0.25 * (1 - k) : 0), z); g.scale.setScalar(k); });
    trees.forEach(function(c, i){ c.rotation.z = Math.sin(s * 1.2 + i * 1.7) * 0.035; c.rotation.x = Math.cos(s * 1.0 + i) * 0.025; });
    boards.forEach(function(b, i){ b.rotation.y = Math.PI / 4 + Math.sin(s * 1.3 + i * 0.8) * 0.07; });
    var ts = t - 2.4, ps = 5.65; ring.material.opacity = 0;
    if (ts < 0){ van.visible = false; }
    else { var tv = ts % 15; van.visible = true; var sc2 = 1, x = ps;
      if (tv < 0.9) { sc2 = Math.max(0.001, ease(tv / 0.9)); ring.material.opacity = 0.6 * (1 - tv / 0.9); ring.scale.setScalar(0.6 + tv * 0.9); }
      else if (tv > 9 && tv < 12){ var f = (tv - 9) / 3; x = ps + 22 * f * f * f; } else if (tv >= 12){ van.visible = false; }
      van.scale.setScalar(sc2); van.position.set(x, Math.sin(s * 7) * (x === ps ? 0.008 : 0.02), 3.2); van.rotation.z = x === ps ? 0 : -0.02 * Math.min(1, (tv - 9));
      wheels.forEach(function(w){ w.rotation.y += (x === ps ? 0 : 0.25); }); }
    var pa = motes.geometry.attributes.position; for (var m = 0; m < N; m++){ var yy = pa.array[m * 3 + 1] + 0.004 * SP; pa.array[m * 3 + 1] = yy > 6 ? 0 : yy; pa.array[m * 3] += Math.sin(s + m) * 0.002; } pa.needsUpdate = true;
    renderer.render(scene, cam);
  }
  var clock = 0;
  if (!opts.manual){ var last = performance.now(); (function loop(now){ clock += Math.min(0.05, (now - last) / 1000); last = now; tick(clock); requestAnimationFrame(loop); })(last); }
  return {tick: tick};
}

try { startScene(THREE, document.getElementById('c')); }
catch (e) { document.getElementById('c').style.display = 'none'; document.getElementById('fb').style.display = 'flex'; }
</script></body></html>"""


# ───────────────────────── Animated panda rider (home page) ─────────────────────────
def _scene_layers():
    rng = random.Random(11)
    pal = ["#cfe0ff", "#dbe8ff", "#ffd9d9", "#fff1c2", "#cff5dc", "#e6dcff"]
    city, x = "", 0
    while x < 1200:
        w = rng.randint(52, 96); w = 1200 - x if 1200 - x < 110 else w
        h = rng.randint(70, 160); c = rng.choice(pal)
        city += f'<rect x="{x}" y="{190-h}" width="{w-4}" height="{h}" rx="5" fill="{c}"/>'
        for wx in range(x + 9, x + w - 16, 15):
            for wy in range(190 - h + 12, 178, 20):
                city += f'<rect x="{wx}" y="{wy}" width="7" height="9" rx="2" fill="#fff" opacity=".85"/>'
        x += w
    bamboo, x = "", 30
    while x < 1200:
        h = rng.randint(150, 210); c = rng.choice(["#4ade80", "#22c55e", "#86efac"])
        bamboo += f'<rect x="{x}" y="{220-h}" width="10" height="{h}" rx="4" fill="{c}"/>'
        for ny in range(220 - h + 26, 216, 38):
            bamboo += f'<rect x="{x-1}" y="{ny}" width="12" height="3" rx="1.5" fill="#15803d" opacity=".55"/>'
        for k in range(3):
            ly = 220 - h + 14 + k * 30; d = 1 if k % 2 == 0 else -1
            bamboo += f'<ellipse cx="{x+5+d*20}" cy="{ly}" rx="22" ry="5" fill="{c}" transform="rotate({-28*d} {x+5+d*20} {ly})"/>'
        x += rng.randint(95, 170)
    clouds = ""
    for cx, cy, sc in [(120, 40, 1), (420, 70, .8), (760, 34, 1.2), (1040, 66, .9)]:
        clouds += (f'<g transform="translate({cx},{cy}) scale({sc})" fill="#fff" opacity=".92"><circle r="22"/><circle cx="26" cy="6" r="18"/>'
                   f'<circle cx="-26" cy="8" r="16"/><rect x="-40" y="8" width="84" height="16" rx="8"/></g>')
    return city, bamboo, clouds

PANDA_HTML = r"""<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box} html,body{margin:0;height:100%;background:transparent;overflow:hidden;font-family:Inter,Helvetica,Arial,sans-serif}
.stage{position:absolute;inset:6px;border-radius:28px;overflow:hidden;border:1px solid #dde6f3;box-shadow:0 12px 34px rgba(40,70,130,.14);
 background:radial-gradient(circle at 88% 18%,#fff6cf 0 40px,rgba(255,226,120,.45) 41px 90px,transparent 91px),linear-gradient(180deg,#cfe3ff 0%,#eaf3ff 62%,#f7fbff 100%)}
.layer{position:absolute;left:0;display:flex;width:2400px;will-change:transform}
.layer svg{flex:none;width:1200px}
.clouds{top:10px;height:120px;animation:mv 90s linear infinite} .clouds svg{height:120px}
.city{bottom:60px;height:190px;animation:mv 34s linear infinite} .city svg{height:190px}
.bamboo{bottom:54px;height:220px;animation:mv 11s linear infinite} .bamboo svg{height:220px}
@keyframes mv{to{transform:translateX(-1200px)}}
.walk{position:absolute;left:0;right:0;bottom:50px;height:12px;background:#cdd7e8}
.road{position:absolute;left:0;right:0;bottom:0;height:52px;background:#2b2c33}
.road::before{content:"";position:absolute;left:0;right:0;top:24px;height:5px;background:repeating-linear-gradient(90deg,#fff 0 38px,transparent 38px 76px);background-size:76px 5px;animation:dash .42s linear infinite}
@keyframes dash{to{background-position:-76px 0}}
.drift{position:absolute;left:calc(50% - 135px);bottom:22px;width:270px;height:234px;animation:drift 7s ease-in-out infinite}
@keyframes drift{0%,100%{transform:translateX(-90px)}50%{transform:translateX(90px)}}
.hopper{width:100%;height:100%;cursor:pointer} .hopper.hop{animation:hop .8s cubic-bezier(.3,.8,.4,1)}
@keyframes hop{0%{transform:none}35%{transform:translateY(-70px) rotate(-14deg)}70%{transform:translateY(0) rotate(4deg)}100%{transform:none}}
.ride{transform-origin:150px 246px;animation:ride .5s ease-in-out infinite}
@keyframes ride{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-4px) rotate(-.8deg)}}
.pbody{transform-origin:140px 170px;animation:pb .5s ease-in-out infinite .08s} @keyframes pb{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
.wheel{transform-box:fill-box;transform-origin:center;animation:spin .45s linear infinite} @keyframes spin{to{transform:rotate(360deg)}}
.ear{transform-box:fill-box;transform-origin:center bottom;animation:ear 1.4s ease-in-out infinite} .ear.r{animation-delay:.3s}
@keyframes ear{0%,100%{transform:rotate(0)}50%{transform:rotate(-9deg)}}
.scarf{transform-box:fill-box;transform-origin:right center;animation:fl .35s ease-in-out infinite alternate} @keyframes fl{from{transform:skewY(-5deg) scaleX(1)}to{transform:skewY(6deg) scaleX(1.18)}}
.blink{transform-box:fill-box;transform-origin:center;animation:bl 4s infinite} @keyframes bl{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}
.speed{position:absolute;height:4px;border-radius:4px;background:linear-gradient(90deg,transparent,#2563eb);opacity:0;animation:sp .7s linear infinite}
@keyframes sp{0%{transform:translateX(30px);opacity:0}30%{opacity:.8}100%{transform:translateX(-60px);opacity:0}}
.bubble{position:absolute;top:16px;left:calc(50% + 40px);background:#fff;border-radius:18px;padding:9px 16px;font-weight:700;font-size:14px;color:#14110f;
 box-shadow:0 10px 26px rgba(40,70,130,.2);border:2px solid #2563eb;animation:flt 3s ease-in-out infinite}
.bubble::after{content:"";position:absolute;left:-10px;bottom:10px;border:8px solid transparent;border-right-color:#2563eb;border-left:0}
.bubble.pop{animation:pop .45s cubic-bezier(.3,1.6,.5,1),flt 3s ease-in-out infinite .45s}
@keyframes flt{0%,100%{margin-top:0}50%{margin-top:-6px}} @keyframes pop{from{transform:scale(.5);opacity:0}to{transform:none;opacity:1}}
.hint{position:absolute;right:16px;bottom:62px;font-size:12px;font-weight:600;color:#fff;background:rgba(37,99,235,.9);padding:4px 11px;border-radius:99px}
@media (prefers-reduced-motion:reduce){*{animation:none !important}}
</style></head><body><div class="stage">
<div class="layer clouds"><svg viewBox="0 0 1200 120">__CLOUDS__</svg><svg viewBox="0 0 1200 120">__CLOUDS__</svg></div>
<div class="layer city"><svg viewBox="0 0 1200 190">__CITY__</svg><svg viewBox="0 0 1200 190">__CITY__</svg></div>
<div class="layer bamboo"><svg viewBox="0 0 1200 220">__BAMBOO__</svg><svg viewBox="0 0 1200 220">__BAMBOO__</svg></div>
<div class="walk"></div><div class="road"></div>
<div class="drift"><div class="hopper" id="h">
<span class="speed" style="left:-30px;top:120px;width:60px"></span><span class="speed" style="left:-10px;top:150px;width:80px;animation-delay:.25s"></span><span class="speed" style="left:-20px;top:182px;width:50px;animation-delay:.5s"></span>
<svg viewBox="0 0 300 260" width="270" height="234" xmlns="http://www.w3.org/2000/svg">
<ellipse cx="150" cy="250" rx="100" ry="7" fill="rgba(0,0,0,.22)"/>
<g class="ride">
 <g transform="translate(88,222)"><g class="wheel"><circle r="22" fill="#25262b"/><circle r="14" fill="#f3f3f3" stroke="#ef4444" stroke-width="5"/><line x1="-12" y1="0" x2="12" y2="0" stroke="#9aa0ab" stroke-width="2"/><line x1="0" y1="-12" x2="0" y2="12" stroke="#9aa0ab" stroke-width="2"/><circle r="3.5" fill="#25262b"/></g></g>
 <g transform="translate(232,222)"><g class="wheel"><circle r="22" fill="#25262b"/><circle r="14" fill="#f3f3f3" stroke="#ef4444" stroke-width="5"/><line x1="-12" y1="0" x2="12" y2="0" stroke="#9aa0ab" stroke-width="2"/><line x1="0" y1="-12" x2="0" y2="12" stroke="#9aa0ab" stroke-width="2"/><circle r="3.5" fill="#25262b"/></g></g>
 <path d="M62 216 Q88 186 114 212" fill="none" stroke="#33343a" stroke-width="5" stroke-linecap="round"/>
 <rect x="78" y="196" width="160" height="12" rx="6" fill="#3a3b42"/><rect x="146" y="208" width="14" height="12" rx="3" fill="#ef4444"/>
 <path d="M230 202 L206 112" stroke="#4a4b52" stroke-width="8" stroke-linecap="round"/>
 <path d="M222 214 L232 222" stroke="#4a4b52" stroke-width="6" stroke-linecap="round"/>
 <line x1="192" y1="112" x2="222" y2="106" stroke="#1c1c20" stroke-width="9" stroke-linecap="round"/>
 <g class="pbody">
  <g><rect x="38" y="70" width="84" height="78" rx="10" fill="#d92d2d"/><rect x="38" y="62" width="84" height="16" rx="7" fill="#b61f1f"/>
  <rect x="54" y="92" width="52" height="30" rx="7" fill="#fff"/><text x="80" y="108" text-anchor="middle" font-family="Inter,Arial" font-weight="800" font-size="13" fill="#2563eb">SD</text><text x="80" y="118" text-anchor="middle" font-family="Inter,Arial" font-weight="700" font-size="7" fill="#14110f">Express</text>
  <rect x="116" y="84" width="14" height="34" rx="5" fill="#b61f1f"/></g>
  <path d="M130 168 Q116 186 110 196" fill="none" stroke="#1c1c20" stroke-width="16" stroke-linecap="round"/>
  <path d="M148 170 Q162 186 172 196" fill="none" stroke="#1c1c20" stroke-width="16" stroke-linecap="round"/>
  <ellipse cx="142" cy="140" rx="37" ry="43" fill="#f7f7f7" stroke="#e1e1e1" stroke-width="2"/>
  <g class="scarf"><path d="M132 112 Q100 104 78 124 Q102 116 130 128 Z" fill="#2563eb"/></g>
  <path d="M158 126 Q186 130 204 112" fill="none" stroke="#1c1c20" stroke-width="15" stroke-linecap="round"/><circle cx="208" cy="109" r="8" fill="#1c1c20"/>
  <g>
   <ellipse class="ear" cx="126" cy="44" rx="13" ry="13" fill="#1c1c20"/><ellipse class="ear r" cx="192" cy="44" rx="13" ry="13" fill="#1c1c20"/>
   <circle cx="159" cy="80" r="41" fill="#fbfbfb" stroke="#e6e6e6" stroke-width="2"/>
   <ellipse cx="141" cy="82" rx="14" ry="17" fill="#1c1c20" transform="rotate(18 141 82)"/><ellipse cx="177" cy="82" rx="14" ry="17" fill="#1c1c20" transform="rotate(-18 177 82)"/>
   <path d="M118 80 L122 80" stroke="#1c1c20" stroke-width="8"/>
   <rect x="122" y="65" width="74" height="31" rx="15.5" fill="rgba(25,28,45,.88)" stroke="#ef4444" stroke-width="6"/>
   <g class="blink"><circle cx="147" cy="81" r="7" fill="#fff"/><circle cx="173" cy="81" r="7" fill="#fff"/><circle cx="150" cy="81" r="3.4" fill="#111"/><circle cx="176" cy="81" r="3.4" fill="#111"/></g>
   <ellipse cx="138" cy="73" rx="8" ry="3" fill="#fff" opacity=".55" transform="rotate(-18 138 73)"/>
   <ellipse cx="179" cy="102" rx="7" ry="4.5" fill="#1c1c20"/><path d="M172 108 Q179 114 187 107" fill="none" stroke="#1c1c20" stroke-width="2.4" stroke-linecap="round"/>
   <circle cx="165" cy="106" r="6" fill="#ff7a8a" opacity=".35"/>
  </g>
 </g>
</g></svg></div></div>
<div class="bubble" id="b">Order picked up! 📦</div><div class="hint">Click the panda!</div>
</div><script>
var m=["Order picked up! 📦","On the way 🛵","Almost there…","Delivered in 15 min ✅"],i=0,b=document.getElementById('b'),h=document.getElementById('h');
function say(t){b.classList.remove('pop');void b.offsetWidth;b.textContent=t;b.classList.add('pop')}
setInterval(function(){i=(i+1)%m.length;say(m[i])},2600);
h.addEventListener('click',function(){h.classList.remove('hop');void h.offsetWidth;h.classList.add('hop');say('Beep beep! 🛎️')});
</script></body></html>"""
_c, _b, _k = _scene_layers()
PANDA_HTML = PANDA_HTML.replace("__CITY__", _c).replace("__BAMBOO__", _b).replace("__CLOUDS__", _k)


# ───────────────────────── 3D panda rider (Live Traffic page) ─────────────────────────
PANDA3D_HTML = r"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;height:100%;background:transparent;overflow:hidden;font-family:Inter,Helvetica,Arial,sans-serif}
#c{position:absolute;inset:0;width:100%;height:100%;cursor:grab;touch-action:none} #c:active{cursor:grabbing}
.fb{display:none;position:absolute;inset:0;align-items:center;justify-content:center;color:#777;font-size:14px}
.tip{position:absolute;right:8px;bottom:6px;font-size:11px;font-weight:600;color:#fff;background:rgba(37,99,235,.9);padding:3px 10px;border-radius:99px;pointer-events:none}
</style></head><body><canvas id="c"></canvas><div class="fb" id="fb">3D panda needs WebGL</div><div class="tip">Drag to turn me</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
(function(){
var cv=document.getElementById('c'),fb=document.getElementById('fb'),R;
try{ if(!window.THREE) throw 0; R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true}); }catch(e){ fb.style.display='flex'; return; }
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches, SP=reduce?.25:1;
R.setPixelRatio(Math.min(window.devicePixelRatio||1,2)); R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFSoftShadowMap;
var scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(30,1.4,.1,100), root=new THREE.Group(); scene.add(root);
scene.add(new THREE.HemisphereLight(0xffffff,0xb7c6e0,.95));
var sun=new THREE.DirectionalLight(0xffffff,.9); sun.position.set(-4,9,6); sun.castShadow=true; sun.shadow.mapSize.set(1024,1024);
var sc=sun.shadow.camera; sc.left=-6; sc.right=6; sc.top=6; sc.bottom=-6; sc.near=1; sc.far=30; sun.shadow.bias=-.0005; scene.add(sun);
var fill=new THREE.PointLight(0x4f8cff,.55,18); fill.position.set(4,2,5); scene.add(fill);

function M(c,o){var p={color:c,roughness:.55,metalness:.04}; if(o) for(var k in o) p[k]=o[k]; return new THREE.MeshStandardMaterial(p);}
function sh(m){m.castShadow=true;m.receiveShadow=true;return m;}
function add(par,geo,mat,x,y,z){var m=sh(new THREE.Mesh(geo,mat)); m.position.set(x||0,y||0,z||0); par.add(m); return m;}
function ell(par,mat,sx,sy,sz,x,y,z,r){var m=add(par,new THREE.SphereGeometry(1,28,22),mat,x,y,z); m.scale.set(sx,sy,sz); return m;}
function limb(a,b,r,mat,par){var A=new THREE.Vector3(a[0],a[1],a[2]),B=new THREE.Vector3(b[0],b[1],b[2]),d=B.clone().sub(A),len=d.length();
 var g=sh(new THREE.Mesh(new THREE.CylinderGeometry(r,r,len,16),mat)); g.position.copy(A).add(B).multiplyScalar(.5);
 g.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()); par.add(g);
 [A,B].forEach(function(p){var s=sh(new THREE.Mesh(new THREE.SphereGeometry(r,16,14),mat)); s.position.copy(p); par.add(s);}); return g;}
function tex(w,h,fn){var c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);var t=new THREE.CanvasTexture(c);t.anisotropy=4;return t;}

var WHITE=M(0xf8f8f8,{roughness:.8}), BLACK=M(0x1b1b20,{roughness:.7}), RED=M(0xd92d2d,{roughness:.45}), DRED=M(0xa81c1c,{roughness:.5}),
    BLUE=M(0x2563eb,{roughness:.6}), GREY=M(0x3a3b42,{roughness:.4,metalness:.4}), LGREY=M(0x9aa0ab,{roughness:.4,metalness:.5});

// ground: soft blue pad + real shadow + moving lane dashes
var pad=new THREE.Mesh(new THREE.CircleGeometry(4.4,48),new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,
  map:tex(256,256,function(g,w,h){var gr=g.createRadialGradient(w/2,h/2,10,w/2,h/2,w/2);gr.addColorStop(0,'rgba(37,99,235,.28)');gr.addColorStop(.6,'rgba(139,92,246,.10)');gr.addColorStop(1,'rgba(37,99,235,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);})}));
pad.rotation.x=-Math.PI/2; pad.position.y=.004; root.add(pad);
var gs=new THREE.Mesh(new THREE.PlaneGeometry(14,14),new THREE.ShadowMaterial({opacity:.24})); gs.rotation.x=-Math.PI/2; gs.receiveShadow=true; root.add(gs);
var dashes=[], lane=[0x2563eb,0xef4444,0xf5b301,0x22c55e];
for(var i=0;i<10;i++){ var d=new THREE.Mesh(new THREE.BoxGeometry(.8,.012,.13),new THREE.MeshBasicMaterial({color:lane[i%4],transparent:true})); d.position.set(-4.5+i*.95,.012,i%2?1.75:-1.75); root.add(d); dashes.push(d); }

// scooter
var sco=new THREE.Group(); root.add(sco);
add(sco,new THREE.BoxGeometry(3.2,.15,.62),GREY,0,.72,0).geometry.translate(0,0,0);
add(sco,new THREE.CylinderGeometry(.1,.1,.34,16),RED,.2,.5,0);
limb([1.55,.55,0],[1.3,2.25,0],.065,GREY,sco);
var bar=limb([1.3,2.27,-.6],[1.3,2.27,.6],.055,BLACK,sco);
function wheel(x){var g=new THREE.Group(); g.position.set(x,.5,0); sco.add(g); var spin=new THREE.Group(); g.add(spin);
 var t=add(spin,new THREE.CylinderGeometry(.5,.5,.26,32),BLACK); t.rotation.x=Math.PI/2;
 var r=add(spin,new THREE.CylinderGeometry(.34,.34,.3,28),M(0xef4444,{roughness:.35,metalness:.2})); r.rotation.x=Math.PI/2;
 var h=add(spin,new THREE.CylinderGeometry(.12,.12,.34,16),LGREY); h.rotation.x=Math.PI/2;
 [.16,-.16].forEach(function(z){ add(spin,new THREE.BoxGeometry(.2,.07,.03),M(0xffffff),.2,0,z); add(spin,new THREE.BoxGeometry(.07,.2,.03),M(0xffffff),0,-.2,z); });
 return spin;}
var wR=wheel(-1.5), wF=wheel(1.5);
var fen=add(sco,new THREE.TorusGeometry(.62,.05,8,24,Math.PI*.9),GREY,-1.5,.5,0); fen.rotation.z=Math.PI*.05;

// panda
var pan=new THREE.Group(); sco.add(pan);
limb([-.15,1.25,.32],[-.3,.85,.34],.2,BLACK,pan); limb([-.15,1.25,-.32],[.5,.85,-.34],.2,BLACK,pan);
ell(pan,BLACK,.34,.15,.2,-.28,.8,.34); ell(pan,BLACK,.34,.15,.2,.55,.8,-.34);
ell(pan,WHITE,.88,.95,.84,-.05,1.8,0);
var scarf=add(pan,new THREE.TorusGeometry(.66,.14,12,40),BLUE,.22,2.62,0); scarf.rotation.x=Math.PI/2; scarf.scale.set(1,1.05,1);
var tail=new THREE.Group(); tail.position.set(-.2,2.55,-.5); pan.add(tail); var tb=add(tail,new THREE.BoxGeometry(.8,.1,.3),BLUE,-.4,0,0);
limb([.35,2.22,.74],[1.3,2.27,.55],.17,BLACK,pan); limb([.35,2.22,-.74],[1.3,2.27,-.55],.17,BLACK,pan);

var box=new THREE.Group(); box.position.set(-1.25,2.2,0); pan.add(box);
add(box,new THREE.BoxGeometry(1,1.45,1.5),RED,0,0,0); add(box,new THREE.BoxGeometry(1.08,.2,1.58),DRED,0,.78,0);
var lab=tex(256,170,function(g,w,h){g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#2563eb';g.font='800 84px Inter,Arial';g.textAlign='center';g.fillText('SD',w/2,92);g.fillStyle='#14110f';g.font='700 32px Inter,Arial';g.fillText('Express',w/2,140);});
[[.77,0],[-.77,Math.PI]].forEach(function(a){ var p=new THREE.Mesh(new THREE.PlaneGeometry(.78,.52),new THREE.MeshBasicMaterial({map:lab})); p.position.set(0,.05,a[0]); p.rotation.y=a[1]; box.add(p); });
add(box,new THREE.BoxGeometry(1.04,.12,.14),BLACK,0,.2,.0).scale.set(1,1,10.7);

var head=new THREE.Group(); head.position.set(.38,3.15,0); pan.add(head);
add(head,new THREE.SphereGeometry(1,40,32),WHITE,0,0,0);
var ears=[]; [1,-1].forEach(function(sd){ var e=new THREE.Group(); e.position.set(-.08,.86,.64*sd); head.add(e); add(e,new THREE.SphereGeometry(.34,24,20),BLACK,0,.1,0); add(e,new THREE.SphereGeometry(.18,16,14),M(0x555560),.12,.1,0).scale.set(.5,1,1); e.rotation.x=.5*sd; ears.push(e);
 var pt=ell(head,BLACK,.16,.34,.27,.86,.08,.43*sd); pt.rotation.x=-.5*sd; });
var strap=add(head,new THREE.TorusGeometry(1.0,.06,10,56),BLACK,0,.13,0); strap.rotation.x=Math.PI/2;
[1,-1].forEach(function(sd){ var ry=sd>0?1.157:1.98, y=.13, z=.4*sd;
 var ring=add(head,new THREE.TorusGeometry(.3,.075,12,36),M(0xef4444,{roughness:.3,metalness:.15}),.94,y,z); ring.rotation.y=ry;
 var lens=add(head,new THREE.CircleGeometry(.29,30),new THREE.MeshStandardMaterial({color:0x151a2e,roughness:.12,metalness:.6,transparent:true,opacity:.62,side:THREE.DoubleSide}),.935,y,z); lens.rotation.y=ry; lens.castShadow=false;
 add(head,new THREE.SphereGeometry(.12,18,16),M(0xffffff,{roughness:.2}),.84,y,z); add(head,new THREE.SphereGeometry(.058,14,12),M(0x050505),.94,y,z*1.0);
 var shine=add(head,new THREE.CircleGeometry(.07,12),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.7}),.965,y+.13,z-.05*sd); shine.rotation.y=ry; });
add(head,new THREE.BoxGeometry(.12,.1,.5),M(0xef4444),1.0,.14,0);
ell(head,BLACK,.1,.075,.13,1.0,-.12,0);
var mg=new THREE.Group(); mg.position.set(.985,-.23,0); mg.rotation.y=Math.PI/2; head.add(mg); var mt=add(mg,new THREE.TorusGeometry(.1,.017,8,20,Math.PI),BLACK,0,.05,0); mt.rotation.z=Math.PI;
[1,-1].forEach(function(sd){ var c=ell(head,M(0xff8a9b,{roughness:.9}),.03,.1,.12,.9,-.2,.5*sd); c.material.transparent=true; c.material.opacity=.5; });

// floating bamboo leaves
var leaves=[]; [[-2.7,3.4,-1.2,.6],[2.8,3.9,-1.4,-.5],[-3.0,1.6,-1,.9],[3.1,1.2,-1.3,-.8],[-2.2,4.3,-1.6,-.3]].forEach(function(l,i){
 var g=new THREE.Group(); g.position.set(l[0],l[1],l[2]); root.add(g); var m=ell(g,M(i%2?0x22c55e:0x4ade80,{roughness:.6}),.62,.05,.16,0,0,0); m.castShadow=false; g.rotation.z=l[3]; g.userData={b:l[3],o:i}; leaves.push(g); });

// camera + interaction
cam.position.set(0,2.6,12.5); cam.lookAt(0,1.9,0);
function fit(){var w=window.innerWidth,h=window.innerHeight; R.setSize(w,h,false); cam.aspect=w/h; cam.lookAt(0,1.9,0); cam.position.z=Math.max(12.5,12.5*1.5/Math.max(.7,w/h)); cam.updateProjectionMatrix();}
fit(); window.addEventListener('resize',fit);
var drag=false,lx=0,user=0;
cv.addEventListener('pointerdown',function(e){drag=true;lx=e.clientX;try{cv.setPointerCapture(e.pointerId)}catch(_){}});
cv.addEventListener('pointermove',function(e){if(drag){user+=(e.clientX-lx)*.012;lx=e.clientX;}});
['pointerup','pointercancel'].forEach(function(n){cv.addEventListener(n,function(){drag=false;});});

var t0=performance.now(), last=t0;
function frame(now){ requestAnimationFrame(frame); var dt=Math.min(.05,(now-last)/1000)*SP; last=now; var t=(now-t0)/1000*SP;
 if(!drag) user*=.985;
 root.rotation.y=-1.0+Math.sin(t*.45)*.28+user;
 wR.rotation.z-=dt*9; wF.rotation.z-=dt*9;
 sco.position.y=Math.sin(t*9)*.022; sco.rotation.z=Math.sin(t*4.5)*.012;
 pan.position.y=Math.abs(Math.sin(t*4.5))*.04;
 head.rotation.z=Math.sin(t*4.5+.6)*.035; head.rotation.y=Math.sin(t*.9)*.12;
 ears.forEach(function(e,i){e.rotation.z=Math.sin(t*3+i)*.09;});
 tail.rotation.z=Math.sin(t*14)*.22; tail.rotation.y=Math.sin(t*9)*.25;
 dashes.forEach(function(d){d.position.x-=dt*3.4; if(d.position.x<-4.7)d.position.x+=9.5; d.material.opacity=Math.max(0,1-Math.pow(Math.abs(d.position.x)/4.7,2));});
 leaves.forEach(function(g){var b=g.userData; g.rotation.z=b.b+Math.sin(t*1.6+b.o)*.35; g.position.y+=Math.sin(t*1.1+b.o)*.002;});
 R.render(scene,cam); }
requestAnimationFrame(frame);
})();
</script></body></html>"""


# ───────────────────────── 3D characters (QR page) ─────────────────────────
_T3 = r"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;height:100%;background:transparent;overflow:hidden;font-family:Inter,Helvetica,Arial,sans-serif}
#c{position:absolute;inset:0;width:100%;height:100%;cursor:grab;touch-action:none} #c:active{cursor:grabbing}
.fb{display:none;position:absolute;inset:0;align-items:center;justify-content:center;color:#777;font-size:14px}
.tip{position:absolute;right:8px;bottom:6px;font-size:11px;font-weight:600;color:#fff;background:rgba(37,99,235,.9);padding:3px 10px;border-radius:99px;pointer-events:none}
</style></head><body><canvas id="c"></canvas><div class="fb" id="fb">3D needs WebGL</div><div class="tip">Drag to turn</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
(function(){
var CFG=__CFG__, cv=document.getElementById('c'), fb=document.getElementById('fb'), R;
try{ if(!window.THREE) throw 0; R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true}); }catch(e){ fb.style.display='flex'; return; }
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches, SP=reduce?.25:1;
R.setPixelRatio(Math.min(window.devicePixelRatio||1,2)); R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFSoftShadowMap;
var scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(30,1.4,.1,120), root=new THREE.Group(); scene.add(root);
scene.add(new THREE.HemisphereLight(0xffffff,0xb7c6e0,1.0));
var sun=new THREE.DirectionalLight(0xffffff,.85); sun.position.set(-4,9,6); sun.castShadow=true; sun.shadow.mapSize.set(1024,1024);
var sc=sun.shadow.camera; sc.left=-8; sc.right=8; sc.top=8; sc.bottom=-8; sc.near=1; sc.far=30; sun.shadow.bias=-.0005; scene.add(sun);
var fill=new THREE.PointLight(0x4f8cff,.45,20); fill.position.set(4,2,6); scene.add(fill);
function M(c,o){var p={color:c,roughness:.55,metalness:.04}; if(o) for(var k in o) p[k]=o[k]; return new THREE.MeshStandardMaterial(p);}
function sh(m){m.castShadow=true;m.receiveShadow=true;return m;}
function add(par,geo,mat,x,y,z){var m=sh(new THREE.Mesh(geo,mat)); m.position.set(x||0,y||0,z||0); par.add(m); return m;}
function ell(par,mat,sx,sy,sz,x,y,z){var m=add(par,new THREE.SphereGeometry(1,28,22),mat,x,y,z); m.scale.set(sx,sy,sz); return m;}
function limb(a,b,r,mat,par){var A=new THREE.Vector3(a[0],a[1],a[2]),B=new THREE.Vector3(b[0],b[1],b[2]),d=B.clone().sub(A),len=d.length();
 var g=sh(new THREE.Mesh(new THREE.CylinderGeometry(r,r,len,16),mat)); g.position.copy(A).add(B).multiplyScalar(.5);
 g.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()); par.add(g);
 [A,B].forEach(function(p){var s=sh(new THREE.Mesh(new THREE.SphereGeometry(r,16,14),mat)); s.position.copy(p); par.add(s);}); return g;}
function tex(w,h,fn){var c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);var t=new THREE.CanvasTexture(c);t.anisotropy=4;return t;}
var SKIN=M(0xf0b48a,{roughness:.8}), NOSE=M(0xe8a479,{roughness:.8}), HAIR=M(0x5b3a29,{roughness:.9}), NAVY=M(0x2b3f73,{roughness:.8}),
    SHOE=M(0x6b4423,{roughness:.6}), BLACK=M(0x1b1b20,{roughness:.6}), CARD=M(0xcb9556,{roughness:.85}), CARDD=M(0xa8733a,{roughness:.85});
function makeHead(par,capCol,panelCol,x,y,k){ var h=new THREE.Group(); h.position.set(x,y,0); h.scale.setScalar(k||1); par.add(h);
 var s=add(h,new THREE.SphereGeometry(.75,36,28),SKIN); s.scale.set(.96,1.05,1);
 ell(h,NOSE,.11,.1,.1,.74,-.06,0);
 [1,-1].forEach(function(d){ ell(h,SKIN,.1,.19,.1,-.02,-.02,.74*d); ell(h,HAIR,.22,.3,.1,-.28,0,.62*d); });
 ell(h,HAIR,.7,.55,.72,-.2,.12,0);
 var cap=new THREE.Group(); cap.position.set(0,.2,0); cap.rotation.z=.12; h.add(cap);
 add(cap,new THREE.SphereGeometry(.82,36,22,0,Math.PI*2,0,Math.PI/2),M(capCol,{roughness:.55,side:THREE.DoubleSide}));
 if(panelCol) add(cap,new THREE.SphereGeometry(.835,36,22,Math.PI-.85,1.7,0,Math.PI/2),M(panelCol,{roughness:.55,side:THREE.DoubleSide}),0,.005,0);
 add(cap,new THREE.SphereGeometry(.08,14,12),M(capCol),0,.82,0);
 var br=ell(cap,M(capCol,{roughness:.5}),.7,.06,.62,.72,0,0); br.rotation.z=-.12; return h; }
var pad=new THREE.Mesh(new THREE.CircleGeometry(CFG.PAD,48),new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,
 map:tex(256,256,function(g,w,h){var gr=g.createRadialGradient(w/2,h/2,10,w/2,h/2,w/2);gr.addColorStop(0,'rgba(37,99,235,.26)');gr.addColorStop(.6,'rgba(139,92,246,.09)');gr.addColorStop(1,'rgba(37,99,235,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);})}));
pad.rotation.x=-Math.PI/2; pad.position.y=.004; root.add(pad);
var gs=new THREE.Mesh(new THREE.PlaneGeometry(30,30),new THREE.ShadowMaterial({opacity:.22})); gs.rotation.x=-Math.PI/2; gs.receiveShadow=true; root.add(gs);

var anim=function(){};
__SCENE__

function fit(){var w=window.innerWidth,h=window.innerHeight; if(w<2||h<2) return; R.setSize(w,h,false); cam.aspect=w/h;
 var d=Math.max(CFG.H/.536,CFG.W/(cam.aspect*.536)); cam.position.set(0,CFG.LY+.7,d); cam.lookAt(0,CFG.LY,0); cam.updateProjectionMatrix();}
fit(); window.addEventListener('resize',fit);
var drag=false,lx=0,user=0;
cv.addEventListener('pointerdown',function(e){drag=true;lx=e.clientX;try{cv.setPointerCapture(e.pointerId)}catch(_){}});
cv.addEventListener('pointermove',function(e){if(drag){user+=(e.clientX-lx)*.012;lx=e.clientX;}});
['pointerup','pointercancel'].forEach(function(n){cv.addEventListener(n,function(){drag=false;});});
var t0=performance.now(), last=t0;
function frame(now){ requestAnimationFrame(frame); if(cv.clientWidth<2) return; var dt=Math.min(.05,(now-last)/1000)*SP; last=now; var t=(now-t0)/1000*SP;
 if(!drag) user*=.985; root.rotation.y=CFG.Y0+Math.sin(t*.45)*CFG.SW+user; anim(t,dt); R.render(scene,cam); }
requestAnimationFrame(frame);
})();
</script></body></html>"""

_MANAGER = r"""
var BLUE=M(0x3b86d0,{roughness:.8}), BLUE2=M(0x5aa0e6,{roughness:.8}), PEN=M(0xef4444);
var pan=new THREE.Group(); root.add(pan); pan.position.x=-.9;
limb([0,1.2,.3],[.02,.3,.3],.21,NAVY,pan); limb([0,1.2,-.3],[.02,.3,-.3],.21,NAVY,pan);
ell(pan,SHOE,.44,.16,.26,.14,.15,.3); ell(pan,SHOE,.44,.16,.26,.14,.15,-.3);
var torso=ell(pan,BLUE,.64,.9,.82,0,1.95,0);
add(pan,new THREE.CylinderGeometry(.2,.22,.3,16),SKIN,0,2.78,0);
[1,-1].forEach(function(d){ var c=add(pan,new THREE.BoxGeometry(.34,.07,.22),BLUE2,.28,2.78,.17*d); c.rotation.set(.0,-.35*d,-.55); });
var head=makeHead(pan,0xf5b301,null,0,3.45,1);
limb([0,2.55,.78],[.28,1.8,.88],.24,BLUE,pan); limb([.28,1.8,.88],[.82,1.72,.5],.2,BLUE,pan); ell(pan,SKIN,.2,.2,.2,.84,1.72,.5);
limb([0,2.55,-.78],[.3,1.85,-.85],.24,BLUE,pan);
var fore=new THREE.Group(); fore.position.set(.3,1.85,-.85); pan.add(fore);
limb([0,0,0],[.55,-.1,.4],.2,BLUE,fore); ell(fore,SKIN,.2,.2,.2,.58,-.1,.42);
var pen=add(fore,new THREE.CylinderGeometry(.03,.03,.5,8),PEN,.7,.0,.5); pen.rotation.set(.3,0,.9);
var board=new THREE.Group(); board.position.set(.92,1.95,0); board.rotation.z=-.4; pan.add(board);
add(board,new THREE.BoxGeometry(.07,1.05,.85),M(0x8a4f22,{roughness:.7}));
var pp=new THREE.Mesh(new THREE.PlaneGeometry(.74,.9),new THREE.MeshBasicMaterial({map:tex(128,160,function(g,w,h){g.fillStyle='#fff';g.fillRect(0,0,w,h);g.strokeStyle='#9bb4dc';for(var i=1;i<9;i++){g.beginPath();g.moveTo(10,i*16);g.lineTo(w-10,i*16);g.stroke();}})}));
pp.position.x=-.045; pp.rotation.y=-Math.PI/2; board.add(pp);
add(board,new THREE.BoxGeometry(.12,.2,.34),M(0x9aa0ab,{metalness:.6,roughness:.35}),0,.54,0);

var boxes=new THREE.Group(); boxes.position.set(1.6,0,0); root.add(boxes);
function lab(kind){return new THREE.MeshBasicMaterial({map:tex(256,128,function(g,w,h){g.fillStyle='#f3deb4';g.fillRect(0,0,w,h);
 if(kind==='qr'){g.fillStyle='#14110f';var r=7;for(var i=0;i<7;i++)for(var j=0;j<7;j++){var e=(i<2&&j<2)||(i>4&&j<2)||(i<2&&j>4);if(e||((i*7+j*3+i*j)%3===0)) g.fillRect(24+i*10,24+j*10,9,9);} g.fillStyle='#14110f';g.font='700 28px Arial';g.fillText('SD-482',110,60);g.font='600 18px Arial';g.fillText('Scan to deliver',110,90);}
 else{g.fillStyle='#6b4423';g.font='800 64px Arial';g.fillText('↑↑',70,86);}})});}
var b1=add(boxes,new THREE.BoxGeometry(1.5,1.25,1.5),CARD,0,.625,0);
add(b1,new THREE.BoxGeometry(.32,.02,1.52),CARDD,0,.64,0); add(boxes,new THREE.BoxGeometry(.3,1.27,1.52),CARDD,0,.625,0).scale.set(.01,1,1);
var top=new THREE.Group(); top.position.set(0,1.88,0); top.rotation.y=.12; boxes.add(top);
add(top,new THREE.BoxGeometry(1.2,1.0,1.2),CARD,0,0,0); add(top,new THREE.BoxGeometry(.28,.02,1.22),CARDD,0,.51,0);
[[.0,.605,0,0],[.0,-.605,0,Math.PI]].forEach(function(a){});
function plane(par,w,h,mat,x,y,z,ry){var m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat); m.position.set(x,y,z); m.rotation.y=ry; par.add(m);}
plane(top,.8,.4,lab('qr'),0,0,.605,0); plane(top,.8,.4,lab('qr'),.605,0,0,Math.PI/2); plane(top,.8,.4,lab('qr'),-.605,0,0,-Math.PI/2);
plane(b1,.9,.45,lab('arrow'),0,-.1,.755,0); plane(b1,.9,.45,lab('arrow'),.755,-.1,0,Math.PI/2); plane(b1,.9,.45,lab('arrow'),-.755,-.1,0,-Math.PI/2);

var ck=new THREE.Sprite(new THREE.SpriteMaterial({transparent:true,depthTest:false,map:tex(128,128,function(g,w,h){g.fillStyle='#22c55e';g.beginPath();g.arc(64,64,56,0,6.3);g.fill();g.strokeStyle='#fff';g.lineWidth=14;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(36,66);g.lineTo(56,86);g.lineTo(94,44);g.stroke();})}));
ck.scale.set(1,1,1); root.add(ck);
anim=function(t,dt){
 fore.rotation.y=Math.sin(t*7)*.12; fore.rotation.x=Math.sin(t*3.5)*.05; pen.position.z=.5+Math.sin(t*7)*.02;
 head.rotation.z=-.07+Math.sin(t*1.6)*.05; head.rotation.y=Math.sin(t*.8)*.1; torso.scale.y=.9+Math.sin(t*2)*.012;
 board.rotation.z=-.4+Math.sin(t*3.5)*.012; top.rotation.y=.12+Math.sin(t*1.2)*.03;
 var p=(t%3.2)/3.2; ck.position.set(.9-.9,3.9+p*1.2,.6); ck.position.x=1.2; ck.material.opacity=Math.sin(Math.PI*Math.min(1,p*1.15)); ck.scale.setScalar(.7+.3*Math.sin(Math.PI*p));
};
"""

_RIDER = r"""
var RED=M(0xd92d2d,{roughness:.35,metalness:.1}), RED2=M(0xb21f1f,{roughness:.4}), SILV=M(0xc4c9d2,{roughness:.3,metalness:.7}), SEAT=M(0x6b3e1f,{roughness:.6}), SHIRT=M(0xe03a3a,{roughness:.8});
var sco=new THREE.Group(); root.add(sco); sco.position.x=-.2;
var board=add(sco,new THREE.BoxGeometry(2.2,.18,.95),RED,.1,.72,0);
ell(sco,RED,1.05,.68,.62,-1.05,1.05,0);
var shield=ell(sco,RED,.36,1.0,.7,1.0,1.4,0); shield.rotation.z=-.22;
ell(sco,RED,.75,.2,.46,1.55,.95,0);
add(sco,new THREE.CylinderGeometry(.05,.05,1.3,10),SILV,.78,1.45,0).rotation.x=Math.PI/2;
ell(sco,SEAT,.8,.16,.42,-.35,1.7,0);
var col=add(sco,new THREE.CylinderGeometry(.09,.09,.7,12),SILV,1.28,1.95,0);
var hl=add(sco,new THREE.SphereGeometry(.33,24,20),RED,1.3,2.38,0); hl.scale.set(.8,1,1);
add(sco,new THREE.CylinderGeometry(.24,.24,.08,24),M(0xf3e6d0,{roughness:.2}),1.6,2.38,0).rotation.z=Math.PI/2;
var bar=add(sco,new THREE.CylinderGeometry(.06,.06,1.2,12),SILV,1.1,2.32,0); bar.rotation.x=Math.PI/2;
add(sco,new THREE.CylinderGeometry(.075,.075,.3,12),BLACK,1.1,2.32,.55).rotation.x=Math.PI/2; add(sco,new THREE.CylinderGeometry(.075,.075,.3,12),BLACK,1.1,2.32,-.55).rotation.x=Math.PI/2;
var mir=new THREE.Group(); mir.position.set(1.15,2.35,.5); sco.add(mir); limb([0,0,0],[-.1,.6,.05],.03,SILV,mir); ell(mir,M(0x1e3a8a,{roughness:.2}),.1,.15,.06,-.1,.72,.05);
var tl=ell(sco,M(0xffb020,{emissive:0xffa000,emissiveIntensity:.5}),.08,.2,.04,1.32,1.45,.7);
add(sco,new THREE.CylinderGeometry(.14,.14,.9,14),BLACK,-1.75,.6,.32).rotation.z=Math.PI/2;
function wheel(x){var g=new THREE.Group(); g.position.set(x,.5,0); sco.add(g); var sp=new THREE.Group(); g.add(sp);
 var t=add(sp,new THREE.CylinderGeometry(.5,.5,.3,32),BLACK); t.rotation.x=Math.PI/2; var r=add(sp,new THREE.CylinderGeometry(.34,.34,.32,28),SILV); r.rotation.x=Math.PI/2;
 var h=add(sp,new THREE.CylinderGeometry(.1,.1,.34,12),M(0x666b75)); h.rotation.x=Math.PI/2;
 [.17,-.17].forEach(function(z){ for(var i=0;i<4;i++){ var b=add(sp,new THREE.BoxGeometry(.6,.045,.02),M(0xeef0f4),0,0,z); b.rotation.z=i*Math.PI/4; } add(sp,new THREE.BoxGeometry(.1,.1,.02),M(0x3b82f6),.24,0,z); }); return sp;}
var wR=wheel(-1.35), wF=wheel(1.55);

var rack=new THREE.Group(); sco.add(rack);
add(rack,new THREE.BoxGeometry(1.1,.05,.9),M(0x8d939e,{metalness:.5}),-1.75,1.55,0);
var cb=new THREE.Group(); cb.position.set(-1.85,2.1,0); sco.add(cb);
add(cb,new THREE.BoxGeometry(1.35,1.0,1.25),M(0xb07a3e,{roughness:.8}),0,0,0); add(cb,new THREE.BoxGeometry(1.4,.12,1.3),M(0x97652f,{roughness:.8}),0,.54,0);

var rid=new THREE.Group(); sco.add(rid);
limb([-.35,1.9,.3],[.55,1.95,.32],.22,NAVY,rid); limb([-.35,1.9,-.3],[.55,1.95,-.32],.22,NAVY,rid);
limb([.55,1.95,.32],[.62,.95,.34],.2,NAVY,rid); limb([.55,1.95,-.32],[.62,.95,-.34],.2,NAVY,rid);
ell(rid,SHOE,.4,.15,.25,.78,.88,.34); ell(rid,SHOE,.4,.15,.25,.78,.88,-.34);
var tor=new THREE.Group(); tor.position.set(-.35,1.95,0); tor.rotation.z=-.1; rid.add(tor);
ell(tor,SHIRT,.55,.85,.62,0,.78,0); add(tor,new THREE.CylinderGeometry(.18,.2,.3,14),SKIN,.03,1.55,0);
[1,-1].forEach(function(d){ var c=add(tor,new THREE.BoxGeometry(.3,.07,.2),SHIRT,.2,1.5,.16*d); c.rotation.set(0,-.3*d,-.5); });
var head=makeHead(tor,0xd92d2d,0xf3ead8,.08,2.3,.86);
[1,-1].forEach(function(d){ limb([0,1.3,.55*d],[.42,.8,.62*d],.21,SHIRT,tor); limb([.42,.8,.62*d],[1.05,.45,.55*d],.16,SKIN,tor); });
var puffs=[]; for(var i=0;i<6;i++){ var pf=ell(root,M(0xcfd6e4,{roughness:1}),.18,.18,.18,-3,.5,0); pf.castShadow=false; pf.material.transparent=true; puffs.push(pf); }
var dashes=[]; for(var i=0;i<16;i++){ var d=new THREE.Mesh(new THREE.BoxGeometry(.9,.012,.14),new THREE.MeshBasicMaterial({color:[0x2563eb,0xef4444,0xf5b301,0x22c55e][i%4],transparent:true})); d.position.set(-12+i*1.6,.012,i%2?1.9:-1.9); root.add(d); dashes.push(d); }
var bg=[], pal=[0x9bbcf5,0xf3a4a4,0xf7d36b,0x8fdcaa,0xc0a9f5,0x7fb0ee];
for(var i=0;i<14;i++){ var h=1.6+((i*37)%5)*.55, w=1.5+((i*17)%3)*.5; var b=new THREE.Mesh(new THREE.BoxGeometry(w,h,1.4),new THREE.MeshStandardMaterial({color:pal[i%6],roughness:.9})); b.position.set(-14+i*2.2,h/2,-6.5); scene.add(b); bg.push(b);
 for(var r=0;r<Math.floor(h/.7);r++) for(var c=0;c<2;c++){ var wn=new THREE.Mesh(new THREE.PlaneGeometry(.32,.36),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.8})); wn.position.set(-.35+c*.7,-h/2+.6+r*.7,.71); b.add(wn); } }
anim=function(t,dt){
 wR.rotation.z-=dt*10; wF.rotation.z-=dt*10; sco.position.y=Math.sin(t*10)*.02; sco.rotation.z=Math.sin(t*5)*.01;
 tor.rotation.z=-.1+Math.sin(t*5)*.025; head.rotation.z=Math.sin(t*5+.6)*.04; head.rotation.y=Math.sin(t*.8)*.1; cb.rotation.z=Math.sin(t*5+1)*.012; mir.rotation.z=Math.sin(t*22)*.03;
 dashes.forEach(function(d){d.position.x-=dt*4.5; if(d.position.x<-12.8)d.position.x+=25.6; d.material.opacity=Math.max(0,1-Math.pow(Math.abs(d.position.x)/12.8,2));});
 bg.forEach(function(b){b.position.x-=dt*1.4; if(b.position.x<-15.4)b.position.x+=30.8;});
 puffs.forEach(function(pf,i){var p=((t*1.3+i/6)%1); pf.position.set(-3.1-p*1.6,.6+p*.5,.2); pf.scale.setScalar(.12+p*.3); pf.material.opacity=.55*(1-p);});
};
"""

MANAGER_HTML = _T3.replace("__CFG__", "{H:5.9,W:6.4,LY:2.2,Y0:-.7,SW:.28,PAD:4.6}").replace("__SCENE__", _MANAGER)
RIDER_HTML = _T3.replace("__CFG__", "{H:6.9,W:7.4,LY:2.15,Y0:-1.0,SW:.26,PAD:4.6}").replace("__SCENE__", _RIDER)

def embed(html, h):
    """st.iframe is the current way to embed HTML; fall back for older Streamlit versions."""
    if hasattr(st, "iframe"): st.iframe(html, height=h)
    else: components.html(html, height=h)

def home():
    names = list(PLACES)
    def go():
        st.session_state.wh = st.session_state.pk or names[0]
        st.session_state.drops = [st.session_state.dl or "Indiranagar"]
        st.session_state.page = "Live Traffic"
    l, r = st.columns([1, 1.3])
    with l:
        st.markdown('<div class="eyebrow" style="margin-top:34px">Delivering a brighter tomorrow</div>'
                    '<h1 class="hero"><span class="ln" style="animation-delay:.15s">Send</span><br><span class="ln" style="animation-delay:.3s">Anything.</span><br><span class="ln o" style="animation-delay:.45s">Anywhere.</span></h1>'
                    '<p class="lbl lead" style="font-size:1.05rem;max-width:430px">Fast, reliable and smart delivery - live traffic routing, multi-drop planning and damage-proof QR scanning, all powered by maths.</p>', unsafe_allow_html=True)
        with st.form("quick"):
            c1, c2, c3 = st.columns([1, 1, .3])
            c1.selectbox("p", names, index=None, placeholder="📦 Pickup location", key="pk", label_visibility="collapsed")
            c2.selectbox("d", names[1:], index=None, placeholder="Delivery location", key="dl", label_visibility="collapsed")
            c3.form_submit_button("→", on_click=go)
        st.markdown('<div class="stats"><div><b>5</b><span class="lbl">Team members</span></div><div><b>3</b><span class="lbl">Smart modules</span></div><div><b>24/7</b><span class="lbl">Live routing</span></div></div>', unsafe_allow_html=True)
    with r:
        embed(SCENE_HTML, 640)
    embed(PANDA_HTML, 320)
    x, y = st.columns(2)
    with x: card('<div class="college">BGS College of Engineering and Technology</div>', "c3")
    with y: card('<div class="year">🎓 1st Year</div>', "c4", .1)
    st.markdown("#### Our Team")
    team = ["PUNEETH S", "MANU G N", "V RAGHUNANDHAN", "PANCHAM GOWDA V R", "PRABHAKAR"]
    for i, (c, n) in enumerate(zip(st.columns(5), team)):
        with c:
            card(f'<div class="tile">{n[0]}</div><div class="name">{n}</div><div class="lbl">Team member {i+1}</div>', f"c{i%5}", .1 * i)
    l, r = st.columns([2, 1])
    with l:
        hrs = list(range(6, 24, 2))
        bars = "".join(f'<div class="bar" style="height:{int(rush(h)*100)}%;animation-delay:{.08*k}s;background:linear-gradient(180deg,{COL(rush(h))},{COL(rush(h))}99)"></div>' for k, h in enumerate(hrs))
        card(f'<div class="name">Rush-hour traffic model</div><div class="lbl">Congestion intensity, 6 AM to 10 PM</div><div class="bars">{bars}</div>', "white", .2)
    with r:
        sw = "".join(f'<span class="sw" style="background:{c}"></span>' for c in ["#2563eb", "#14110f", "#22c55e", "#f5b301", "#38bdf8", "#ef4444"])
        card(f'<div class="name">Route colours</div><div class="lbl">Red · yellow · green on the map</div>{sw}', "white", .3)

def traffic():
    t1, t2 = st.columns([1.5, 1], vertical_alignment="center")
    with t1:
        st.markdown("## 🗺️ Live Traffic & Delivery Route")
        st.caption("Plan the fastest drop order, pick a road, and watch the rider go. Drag the panda to turn it around.")
    with t2: embed(PANDA3D_HTML, 270)
    names = list(PLACES)
    c1, c2 = st.columns([1, 2])
    st.session_state.setdefault("wh", names[0]); st.session_state.setdefault("drops", ["Indiranagar", "Koramangala", "Jayanagar"])
    wh = c1.selectbox("Warehouse / start", names, key="wh")
    drops = c2.multiselect("Delivery stops (1 stop = fastest route, 2+ = optimised multi-drop)", names[1:], key="drops")
    now = dt.datetime.utcnow() + dt.timedelta(hours=5, minutes=30)
    hour = st.slider("Time of day (hours, IST)", 0.0, 24.0, round(now.hour + now.minute / 60, 1), 0.5)
    if not drops:
        st.info("Pick at least one delivery stop."); return
    bucket = int(now.timestamp() // 300)  # traffic refreshes every 5 min
    pts = tuple([PLACES[wh]] + [PLACES[d] for d in drops])
    scale = 1 + 0.8 * rush(hour)
    if len(pts) > 2:
        M = [[x * scale for x in row] for row in get_matrix(pts)]
        order = tsp(M); pts = tuple(pts[i] for i in order); stops = [wh] + [drops[i - 1] for i in order[1:]]
    else:
        stops = [wh, drops[0]]
    routes = get_routes(pts)
    info = []
    for rt in routes:
        segs = segments(rt, bucket, hour)
        info.append((rt, segs, sum(seg_time_h(d, c) for _, c, d in segs) * 60, sum(d for *_, d in segs)))
    best = min(range(len(info)), key=lambda i: info[i][2])

    # ---- route chooser (Google-Maps style: pick one of the alternatives) ----
    labels = [f"Route {i+1} · {e:.0f} min · {d:.1f} km" + ("  ⚡ Fastest" if i == best else "") for i, (_, _, e, d) in enumerate(info)]
    if len(info) > 1:
        sel = labels.index(st.radio("🛣️ Choose a route", labels, index=best, horizontal=True))
        slowest = max(i[2] for i in info)
        st.caption(f"{len(info)} different road routes found - the fastest saves {slowest - info[best][2]:.0f} min vs the slowest. Grey = alternatives, coloured = selected route (traffic).")
    else:
        sel = best
        st.caption("Only one road route exists for this trip.")

    # ---- map: centre + zoom computed by hand so the route is always framed correctly ----
    allpts = [p for rt, *_ in info for p in rt]
    lats, lons = [p[0] for p in allpts], [p[1] for p in allpts]
    ctr = ((min(lats) + max(lats)) / 2, (min(lons) + max(lons)) / 2)
    span_lon, span_lat = max(max(lons) - min(lons), 1e-3), max(max(lats) - min(lats), 1e-3)
    zoom = min(math.log2(800 * 360 / (256 * span_lon)), math.log2(450 * 360 * math.cos(math.radians(ctr[0])) / (256 * span_lat)))
    m = folium.Map(location=ctr, zoom_start=max(3, min(16, int(zoom))), tiles=None)
    folium.TileLayer("OpenStreetMap", name="Street map").add_to(m)   # free, no API key
    folium.TileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
                     attr="Esri, Maxar, Earthstar Geographics", name="Satellite").add_to(m)

    for i, (rt, segs, eta, dist) in enumerate(info):        # alternatives first (grey, underneath)
        if i == sel: continue
        folium.PolyLine(rt, color="#ffffff", weight=10, opacity=.9).add_to(m)
        folium.PolyLine(rt, color="#8a94a6", weight=6, opacity=.95,
                        tooltip=f"Route {i+1}: {eta:.0f} min · {dist:.1f} km").add_to(m)
    rt, segs, eta, dist = info[sel]                          # selected route on top, coloured by congestion
    folium.PolyLine(rt, color="#22c55e" if sel == best else "#4c9cf0", weight=16, opacity=.35).add_to(m)
    folium.PolyLine(rt, color="#ffffff", weight=11, opacity=1).add_to(m)
    for s, c, d in segs:
        folium.PolyLine(s, color=COL(c), weight=7, opacity=1, tooltip=f"Route {sel+1}: congestion {c:.0%}").add_to(m)
    for i, s in enumerate(stops):
        folium.Marker(PLACES[s], tooltip=s, icon=folium.DivIcon(html=f'<div style="font-size:26px;transform:translate(-50%,-100%)">{"🏭" if i==0 else "📦"}</div>')).add_to(m)
    p = st.slider("🛵 Rider progress", 0, 100, 0, help="Drag to move the delivery bike along the route")
    pos = rt[min(len(rt) - 1, int(p / 100 * (len(rt) - 1)))]
    folium.Circle(pos, radius=250, color="#4c9cf0", fill=True, fill_opacity=.3).add_to(m)
    folium.Marker(pos, tooltip="Delivery rider", icon=folium.DivIcon(html='<div style="font-size:38px;transform:translate(-50%,-50%)">🛵</div>')).add_to(m)
    folium.LayerControl(collapsed=True).add_to(m)
    a, b, c = st.columns(3)
    with a: card(f'<div class="stat">{eta:.0f} min</div><div class="lbl">ETA (Route {sel+1}{" · fastest" if sel == best else ""})</div>', "c4")
    with b: card(f'<div class="stat">{dist:.1f} km</div><div class="lbl">Distance</div>', "c1", .1)
    with c: card('<span class="dot" style="background:#ef4444"></span>Congested<br><span class="dot" style="background:#f5b301"></span>Slightly busy<br><span class="dot" style="background:#22c55e"></span>Clear', "c0", .2)
    st.markdown("**Delivery order:** " + " → ".join(stops))
    st_folium(m, height=520, use_container_width=True, returned_objects=[])
    with st.expander("📐 Math used here"):
        st.markdown("""
- **Haversine:** `d = 2R·asin√(sin²(Δφ/2) + cosφ₁cosφ₂sin²(Δλ/2))`, R = 6371 km.
- **Rush-hour model:** `rush(h) = 0.25 + e^(-(h-9)²/4.5) + e^(-(h-18)²/4.5)` (Gaussian peaks at 9 AM and 6 PM).
- **Speed & time per segment:** `v = v₀(1 − 0.75c)`, `t = d / v`; route time = Σt. Fastest route = `argmin` of total time.
- **Alternatives:** OSRM alternatives + detours through a side waypoint (kept only if < 75 % of road points overlap). Every route is timed with the congestion model; the fastest gets a green glow.\n- **Colours:** c > 0.6 red, 0.3–0.6 yellow, else green (selected route); alternatives are grey.
- **Multi-drop (TSP):** time matrix → nearest-neighbour start → **2-opt** swaps while total time drops.
- Roads come from OSRM (OpenStreetMap). Free OSRM has no live traffic, so congestion is modelled; plug in a TomTom/Google Traffic API key for real data.
""")

def qr_tool():
    st.markdown("## 📦 Damage-proof QR Delivery Scanner")
    ss = st.session_state
    ss.setdefault("parcels", {})
    t1, t2 = st.tabs(["🏬 Store manager", "🛵 Delivery person"])
    with t1:
        c1, c2 = st.columns([2.2, 1], vertical_alignment="center")
        with c2: embed(MANAGER_HTML, 330)
        with c1:
            txt = st.text_area("Paste codes (one per line, optional `code, item`)", height=120)
            n = st.number_input("…or generate demo parcels", 1, 30, 6)
            a, b = st.columns(2)
        if a.button("Load pasted codes"):
            for ln in txt.splitlines():
                if ln.strip():
                    code, _, item = ln.partition(",")
                    ss.parcels[code.strip().upper()] = dict(item=item.strip() or "Parcel", status="Pending")
        if b.button("Generate demo batch"):
            codes = []
            while len(codes) < n:  # keep every pair at edit distance >= 6 → errors are correctable
                c = "SD" + "".join(random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ23456789", k=10))
                if all(lev(c, o) >= 6 for o in codes): codes.append(c)
            ss.parcels = {c: dict(item=f"Parcel {i+1}", status="Pending") for i, c in enumerate(codes)}
        cols = st.columns(4)
        for i, (code, v) in enumerate(ss.parcels.items()):
            q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=5, border=2)
            q.add_data(code); q.make(fit=True)
            with cols[i % 4]:
                st.image(q.make_image().get_image(), caption=f"{code}\n{v['status']}")
    with t2:
        with st.empty():                       # fixed slot: nothing above the camera shifts or reloads
            if not ss.get("cam_on"): embed(RIDER_HTML, 290)
        if not ss.parcels:
            st.info("Manager must load codes first."); return
        done = sum(v["status"] != "Pending" for v in ss.parcels.values())
        st.progress(done / len(ss.parcels), f"{done}/{len(ss.parcels)} delivered")
        maxd = st.slider("Max damaged characters tolerated", 0, 5, 3)
        if ss.get("cam_on"):   # camera only starts after a click, so the browser can show its permission prompt
            st.button("✖ Close camera", key="cam_off", on_click=lambda: ss.update(cam_on=False))
            cam = st.camera_input("Scan parcel QR", key="parcel_cam")
        else:
            st.button("📷 Open camera", key="cam_open", on_click=lambda: ss.update(cam_on=True))
            cam = None
        up = st.file_uploader("…or upload a photo", type=["png", "jpg", "jpeg"])
        typed = st.text_input("…or type what you can read of the code")
        raw = ""
        img = cam or up
        if img:
            arr = cv2.cvtColor(np.array(Image.open(img).convert("RGB")), cv2.COLOR_RGB2BGR)
            det = cv2.QRCodeDetector()
            for s in (1, .5, 1.5, 2):
                im = cv2.resize(arr, None, fx=s, fy=s)
                g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
                for x in (im, cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]):
                    raw = det.detectAndDecode(x)[0] or raw
                if raw: break
            if not raw: st.warning("QR too damaged to decode - type the visible characters below.")
        raw = (raw or typed).strip().upper()
        if raw:
            ranked = sorted((lev(raw, c), c) for c in ss.parcels)
            (d1, best), d2 = ranked[0], (ranked[1][0] if len(ranked) > 1 else 99)
            if d1 <= maxd and d2 - d1 >= 2:
                if ss.parcels[best]["status"] == "Pending":
                    ss.parcels[best]["status"] = "Delivered ✅"
                    st.rerun()  # redraw now so the progress bar and parcel list show the new status immediately
                card(f'<b>✅ Matched {best} - marked as delivered</b><br>Item: {ss.parcels[best]["item"]}<br>Damaged characters: {d1} · confidence {1 - d1/len(best):.0%}', "c4")
            else:
                card(f'<b>❌ No safe match</b><br>Closest: {best} (distance {d1}, runner-up {d2}). Rescan or type more characters.', "c2")
    with st.expander("📐 Math used here"):
        st.markdown("""
- **Reed–Solomon over GF(256):** QR level **H** adds redundancy so up to ~30% of the symbol can be missing and still decode.
- **Levenshtein distance** (dynamic programming) = minimum insert/delete/substitute edits between the scanned and stored code.
- **Error-correcting code design:** generated codes keep pairwise distance `D ≥ 6`, so any read with ≤ `⌊(D−1)/2⌋ = 2` errors has exactly one nearest code.
- **Accept rule:** nearest distance ≤ limit **and** runner-up is ≥ 2 edits further away (margin test) → no wrong parcel is ever marked delivered.
- **Confidence** = `1 − d/length`.
""")

# ───────────────────────── Navigation ─────────────────────────
st.session_state.setdefault("page", "Home")
def _ship(): st.session_state.page = "Live Traffic"
with st.container(key="nav"):
    n1, n2, n3 = st.columns([1.2, 2.6, 1.1], vertical_alignment="center")
    n1.markdown('<div class="nav-brand">Smart Delivery<span>.</span></div>', unsafe_allow_html=True)
    n2.radio("nav", ["Home", "Live Traffic", "QR Scanner"], key="page", horizontal=True, label_visibility="collapsed")
    n3.button("Ship Now", key="gs", on_click=_ship)
page = st.session_state.page
{"Home": home, "Live Traffic": traffic, "QR Scanner": qr_tool}[page]()
