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
.stApp {background:radial-gradient(900px 600px at 90% -5%, #ffe2cd, transparent 60%), radial-gradient(700px 500px at 0% 100%, #ffffff, transparent 70%), #f7f1ec;}
footer, #MainMenu, [data-testid="stToolbarActions"], [data-testid="stMainMenu"], [data-testid="stDeployButton"], [data-testid="stHeaderActionElements"] {display:none !important;}
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {display:flex !important; visibility:visible !important; opacity:1 !important; z-index:999999;}
@media (min-width:769px){ [data-testid="stSidebarCollapseButton"] {display:none !important;} }
header {background:transparent;}
.block-container {padding-top:2rem; max-width:1200px;}
@keyframes up {from{opacity:0;transform:translateY(28px) scale(.97)}to{opacity:1;transform:none}}
@keyframes bob {0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes grow {from{transform:scaleY(.05)}to{transform:scaleY(1)}}
.clay {position:relative;border-radius:26px;padding:22px 26px;margin:7px 0;background:#fff;border:1px solid #f0e6dc;box-shadow:0 10px 30px rgba(120,80,40,.08);
 animation:up .8s cubic-bezier(.2,.9,.3,1) both; transition:transform .45s cubic-bezier(.2,.9,.3,1), box-shadow .45s, border-color .45s;}
.clay:hover {transform:translateY(-8px) scale(1.02);border-color:#ff6a1a;box-shadow:0 24px 50px rgba(255,106,26,.22);}
.c0{background:linear-gradient(145deg,#fff6e0,#fff)} .c1{background:linear-gradient(145deg,#e9f5ff,#fff)}
.c2{background:linear-gradient(145deg,#ffe9e2,#fff)} .c3{background:linear-gradient(145deg,#fff0e4,#fff)}
.c4{background:linear-gradient(145deg,#e6f8ec,#fff)}
.eyebrow {color:#8a7f76;font-size:.75rem;letter-spacing:.22em;text-transform:uppercase;} .lbl {color:#7a6f66;font-size:.92rem;}
h1.hero {font-size:4rem;font-weight:800;line-height:1.02;margin:14px 0;color:#14110f;letter-spacing:-.03em;animation:up .9s both;}
h1.hero span {color:#ff6a1a;}
.college {font-size:1.5rem;font-weight:800;text-align:center;} .year {text-align:center;font-weight:700;color:#ff6a1a;}
.stat {font-size:2.2rem;font-weight:800;color:#14110f;line-height:1.1;}
.stats {display:flex;margin-top:26px;} .stats div {padding:0 26px;border-left:1px solid #d9cdc2;} .stats div:first-child {padding-left:0;border:0;}
.stats b {font-size:1.5rem;font-weight:800;display:block;}
.tile {width:46px;height:46px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.3rem;font-weight:800;color:#fff;
 background:linear-gradient(135deg,#ff8a3d,#ff5a0a);margin-bottom:12px;box-shadow:0 8px 20px rgba(255,106,26,.4);}
.name {font-size:1.05rem;font-weight:700;}
.bars {display:flex;align-items:flex-end;gap:10px;height:120px;margin-top:14px;}
.bar {flex:1;border-radius:8px;background:linear-gradient(180deg,#ff8a3d,#ff5a0a);transform-origin:bottom;animation:grow 1.1s cubic-bezier(.2,.9,.3,1) both;}
.sw {display:inline-block;width:42px;height:42px;border-radius:14px;margin:8px 8px 0 0;transition:transform .3s;border:1px solid #eee;} .sw:hover {transform:translateY(-6px) rotate(-6deg);}
.dot {display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:8px;vertical-align:middle;}
.art {animation:bob 6s ease-in-out infinite;filter:drop-shadow(0 30px 30px rgba(120,70,30,.25));}
section[data-testid="stSidebar"] {background:linear-gradient(180deg,#ffffff 0%,#fff1e6 100%);border-right:1px solid #f0e6dc;}
.brand {font-size:1.5rem;font-weight:800;margin:6px 0 24px 6px;letter-spacing:-.03em;} .brand span {color:#ff6a1a;}
section[data-testid="stSidebar"] div[role="radiogroup"] {gap:6px;}
section[data-testid="stSidebar"] div[role="radiogroup"] label {width:100%;padding:11px 18px;border-radius:999px;transition:background .3s, transform .3s;cursor:pointer;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {background:#ffe3cf;transform:translateX(6px);}
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {display:none;}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {font-weight:500;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {background:#14110f;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {color:#fff;font-weight:700;}
.stButton>button {border:0;border-radius:999px;padding:.55rem 1.6rem;color:#fff;font-weight:600;background:#14110f;transition:transform .3s, box-shadow .3s;}
.stButton>button:hover {transform:translateY(-3px) scale(1.04);color:#fff;box-shadow:0 12px 26px rgba(20,17,15,.3);}
[data-testid="stForm"] {background:#fff;border-radius:999px;padding:8px 12px;border:1px solid #f0e6dc;box-shadow:0 14px 34px rgba(120,80,40,.12);}
[data-testid="stForm"] div[data-baseweb="select"]>div {background:transparent;border:0;box-shadow:none;}
[data-testid="stForm"] button {width:48px;height:48px;padding:0;border-radius:50%;background:#ff6a1a;font-size:1.3rem;box-shadow:0 10px 22px rgba(255,106,26,.45);}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.stApp {background:radial-gradient(900px 620px at 85% 8%, #ffe7d6, transparent 60%), radial-gradient(700px 500px at 0% 100%, #fff, transparent 70%), linear-gradient(120deg,#fbf6f2,#f4eae2 55%,#fbf7f4) !important;}
.stApp::before {content:"";position:fixed;inset:-30%;pointer-events:none;z-index:0;background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.55) 49%,transparent 57%);animation:sweep 16s ease-in-out infinite;}
@keyframes sweep {0%,100%{transform:translateX(-12%)}50%{transform:translateX(14%)}}
.block-container {position:relative;z-index:1;}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] {display:none !important;}
@keyframes rise {from{opacity:0;transform:translateY(38px);filter:blur(8px)}to{opacity:1;transform:none;filter:blur(0)}}
/* floating pill navigation */
.st-key-nav {position:sticky;top:12px;z-index:60;background:rgba(255,255,255,.92);backdrop-filter:blur(16px);border:1px solid #fff;border-radius:999px;padding:8px 14px 8px 28px;box-shadow:0 16px 44px rgba(120,80,40,.14);animation:rise .8s both;}
.nav-brand {font-weight:800;font-size:1.45rem;letter-spacing:-.04em;} .nav-brand span {color:#ff6a1a;}
.st-key-nav div[role="radiogroup"] {justify-content:center;gap:4px;flex-wrap:wrap;}
.st-key-nav div[role="radiogroup"] label {padding:6px 14px;border-radius:999px;cursor:pointer;position:relative;transition:transform .3s;}
.st-key-nav div[role="radiogroup"] label:hover {transform:translateY(-2px);}
.st-key-nav div[role="radiogroup"] label > div:first-child {display:none;}
.st-key-nav div[role="radiogroup"] label p {font-size:.9rem;font-weight:500;}
.st-key-nav div[role="radiogroup"] label::after {content:"";position:absolute;left:50%;bottom:0;width:0;height:3px;border-radius:3px;background:#ff6a1a;transition:width .35s,left .35s;}
.st-key-nav div[role="radiogroup"] label:hover::after, .st-key-nav div[role="radiogroup"] label:has(input:checked)::after {width:22px;left:calc(50% - 11px);}
.st-key-nav div[role="radiogroup"] label:has(input:checked) p {font-weight:700;}
.st-key-gs {display:flex;justify-content:flex-end;}
.st-key-gs button {background:#000 !important;padding:.55rem 1.5rem !important;}
.st-key-gs button p::after {content:"→";color:#ff6a1a;font-weight:800;margin-left:10px;display:inline-block;transition:transform .35s;}
.st-key-gs button:hover p::after {transform:translateX(6px);}
/* hero */
h1.hero {font-size:clamp(2.8rem,6vw,4.7rem);line-height:1;margin:16px 0 18px;}
h1.hero .ln {display:inline-block;animation:rise .9s cubic-bezier(.2,.9,.3,1) both;}
h1.hero .o {color:#ff6a1a;}
.eyebrow {animation:rise .8s .05s both;} .lead {animation:rise 1s .55s both;}
.stats {animation:rise 1s .9s both;}
.clay {animation-fill-mode:backwards;}
@supports (animation-timeline: view()) { .clay {animation:up linear both;animation-timeline:view();animation-range:entry 0% cover 28%;animation-fill-mode:backwards;} }
@media (prefers-reduced-motion: reduce){ *{animation-duration:.01s !important;transition-duration:.01s !important;} }
</style>
""", unsafe_allow_html=True)


# ───────────────────────── Aurora night theme (overrides the styles above) ─────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&display=swap');
@property --ang {syntax:'<angle>'; inherits:false; initial-value:0deg;}
:root {--ink:#f5f2ff; --mute:#a9a1c7; --o:#ff7a1a; --pk:#ff2e88; --vi:#8b5cf6; --cy:#22d3ee; --lime:#b6ff3b;}

/* ---- base + living background ---- */
html, body, [class*="css"], .stApp {color:var(--ink) !important;}
.stApp {background:#07060d !important;}
.stApp::before {content:"";position:fixed;inset:-25%;z-index:0;pointer-events:none;filter:blur(36px);
 background:
  radial-gradient(38% 34% at 14% 18%, rgba(255,106,26,.42), transparent 70%),
  radial-gradient(34% 40% at 86% 14%, rgba(139,92,246,.46), transparent 70%),
  radial-gradient(40% 38% at 72% 88%, rgba(255,46,136,.34), transparent 70%),
  radial-gradient(30% 30% at 18% 92%, rgba(34,211,238,.26), transparent 70%) !important;
 animation:aurora 24s ease-in-out infinite alternate !important;}
@keyframes aurora {0%{transform:translate3d(-4%,-3%,0) rotate(0deg) scale(1)} 50%{transform:translate3d(3%,2%,0) rotate(6deg) scale(1.12)} 100%{transform:translate3d(5%,-2%,0) rotate(-6deg) scale(1.2)}}
/* cursor spotlight + film grain */
.stApp::after {content:"";position:fixed;inset:0;z-index:0;pointer-events:none;
 background:
  radial-gradient(520px circle at var(--mx,72%) var(--my,18%), rgba(255,150,70,.16), transparent 62%),
  url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.09'/%3E%3C/svg%3E");}
header {background:transparent !important;}
.block-container {max-width:1200px;}

/* ---- type ---- */
h1.hero, .nav-brand, .stat, .stats b, .college, .name, .stMarkdown h2, .stMarkdown h4 {font-family:'Space Grotesk','Inter',sans-serif;}
h1.hero {color:#fff;letter-spacing:-.045em;filter:drop-shadow(0 0 36px rgba(255,70,120,.28));}
h1.hero .o {background:linear-gradient(90deg,#ff7a1a,#ff2e88,#8b5cf6,#22d3ee,#ff7a1a);background-size:300% 100%;
 -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent;
 animation:rise .9s cubic-bezier(.2,.9,.3,1) both, flow 7s linear infinite;}
@keyframes flow {to{background-position:300% 0}}
.eyebrow {color:var(--cy) !important;}
.lbl, .lead {color:var(--mute) !important;}
.live {display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:10px;background:var(--cy);animation:ping 1.8s infinite;}
@keyframes ping {0%{box-shadow:0 0 0 0 rgba(34,211,238,.7)} 100%{box-shadow:0 0 0 14px rgba(34,211,238,0)}}
.stMarkdown h2 {background:linear-gradient(90deg,#fff 10%,#ffc29a 55%,#ff7fbd);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;}
.stMarkdown h4 {color:#fff;}
.stats div {border-color:rgba(255,255,255,.16) !important;}
.stats b, .stat {background:linear-gradient(120deg,#fff,#ffb27a);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;}
.year {color:var(--lime) !important;}

/* ---- floating glass nav ---- */
.st-key-nav {background:rgba(16,12,30,.62) !important;border:1px solid rgba(255,255,255,.12) !important;
 box-shadow:0 24px 70px rgba(0,0,0,.55), 0 0 50px rgba(139,92,246,.18), inset 0 1px 0 rgba(255,255,255,.1) !important;}
.nav-brand {color:#fff;} .nav-brand span {background:linear-gradient(135deg,#ff7a1a,#ff2e88);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;}
.st-key-nav div[role="radiogroup"] label {padding:7px 18px;}
.st-key-nav div[role="radiogroup"] label::after {display:none;}
.st-key-nav div[role="radiogroup"] label p {color:var(--mute);transition:color .3s;}
.st-key-nav div[role="radiogroup"] label:hover p {color:#fff;}
.st-key-nav div[role="radiogroup"] label:has(input:checked) {background:linear-gradient(135deg,#ff7a1a,#ff2e88 70%,#8b5cf6);box-shadow:0 8px 26px rgba(255,46,136,.5);}
.st-key-nav div[role="radiogroup"] label:has(input:checked) p {color:#fff;}

/* ---- glass cards with a spinning light-edge on hover ---- */
.clay {background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.02)) !important;border:1px solid rgba(255,255,255,.1) !important;
 backdrop-filter:blur(16px);color:var(--ink);overflow:hidden;box-shadow:0 22px 56px rgba(0,0,0,.4), inset 0 1px 0 rgba(255,255,255,.1);}
.clay::before {content:"";position:absolute;inset:0;border-radius:inherit;padding:1.6px;pointer-events:none;opacity:0;transition:opacity .4s;
 background:conic-gradient(from var(--ang),transparent 0 55%,#ff7a1a,#ff2e88,#8b5cf6,#22d3ee,transparent);
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:spin 3.5s linear infinite;}
@keyframes spin {to{--ang:360deg}}
.clay:hover {border-color:transparent !important;box-shadow:0 30px 80px rgba(255,70,120,.25), 0 0 0 1px rgba(255,140,80,.25) !important;}
.clay:hover::before {opacity:1;}
.clay.c0 {background:radial-gradient(120% 100% at 0% 0%,rgba(255,176,32,.30),transparent 62%),rgba(255,255,255,.04) !important;}
.clay.c1 {background:radial-gradient(120% 100% at 0% 0%,rgba(34,211,238,.28),transparent 62%),rgba(255,255,255,.04) !important;}
.clay.c2 {background:radial-gradient(120% 100% at 0% 0%,rgba(255,46,136,.30),transparent 62%),rgba(255,255,255,.04) !important;}
.clay.c3 {background:radial-gradient(120% 100% at 0% 0%,rgba(255,122,26,.30),transparent 62%),rgba(255,255,255,.04) !important;}
.clay.c4 {background:radial-gradient(120% 100% at 0% 0%,rgba(182,255,59,.22),transparent 62%),rgba(255,255,255,.04) !important;}
.tile {background:linear-gradient(135deg,#ff7a1a,#ff2e88 60%,#8b5cf6);box-shadow:0 10px 28px rgba(255,46,136,.5);}
.bar {background:linear-gradient(180deg,#22d3ee,#8b5cf6 40%,#ff2e88 72%,#ff7a1a);box-shadow:0 0 18px rgba(139,92,246,.45);}
.sw {border-color:rgba(255,255,255,.25);box-shadow:0 8px 20px rgba(0,0,0,.4);}

/* ---- buttons + quick-route form ---- */
.stButton>button, .st-key-gs button {background:linear-gradient(120deg,#ff7a1a,#ff2e88 55%,#8b5cf6) !important;background-size:200% 200% !important;
 animation:flowbg 6s ease infinite;color:#fff !important;box-shadow:0 12px 34px rgba(255,46,136,.4);}
@keyframes flowbg {0%,100%{background-position:0% 50%} 50%{background-position:100% 50%}}
.stButton>button:hover {box-shadow:0 18px 44px rgba(255,46,136,.65);}
.st-key-gs button p::after {color:#fff;}
[data-testid="stForm"] {background:rgba(255,255,255,.07) !important;border:1px solid rgba(255,255,255,.14) !important;backdrop-filter:blur(14px);
 box-shadow:0 24px 60px rgba(0,0,0,.45), 0 0 50px rgba(255,106,26,.16);}
[data-testid="stForm"] button {background:linear-gradient(135deg,#ff7a1a,#ff2e88) !important;box-shadow:0 10px 26px rgba(255,46,136,.55) !important;}
[data-testid="stExpander"] {background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:18px;}

/* ---- marquee ---- */
.ticker {overflow:hidden;white-space:nowrap;margin:34px 0 10px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);}
.ticker .t {display:inline-flex;animation:marq 34s linear infinite;}
.ticker:hover .t {animation-play-state:paused;}
.ticker span {font:700 2.6rem/1.2 'Space Grotesk','Inter',sans-serif;letter-spacing:-.03em;padding-right:34px;color:transparent;-webkit-text-stroke:1.2px rgba(255,255,255,.38);}
.ticker span.f {-webkit-text-stroke:0;background:linear-gradient(90deg,#ff7a1a,#ff2e88,#8b5cf6);-webkit-background-clip:text;background-clip:text;}
@keyframes marq {to{transform:translateX(-50%)}}

/* ---- embeds: 3D scene glow, map frame, hidden helper iframe ---- */
iframe[height="640"] {filter:drop-shadow(0 0 70px rgba(255,90,60,.38));}
iframe[title*="folium"] {border-radius:26px;border:1px solid rgba(255,255,255,.14);box-shadow:0 30px 90px rgba(0,0,0,.55), 0 0 70px rgba(139,92,246,.25);}
[data-testid="stElementContainer"]:has(iframe[height="0"]) {position:absolute;height:0;overflow:hidden;margin:0;}
@media (max-width:768px){ .ticker span{font-size:1.7rem} }
@media (prefers-reduced-motion: reduce){ .stApp::before,.ticker .t,.clay::before,h1.hero .o{animation:none !important} }
</style>
""", unsafe_allow_html=True)

TICKER = ('<div class="ticker"><div class="t">' + ('<span>Live traffic routing</span><span class="f">✦</span>'
          '<span>Multi-drop planner</span><span class="f">✦</span><span>Damage-proof QR</span><span class="f">✦</span>'
          '<span class="f">Haversine · 2-opt · Levenshtein</span><span>✦</span>') * 2 + '</div></div>')

SPOT_JS = """<script>
try{var p=window.parent; if(!p.__sdSpot){p.__sdSpot=1; p.addEventListener('pointermove',function(e){
 var d=p.document.documentElement; d.style.setProperty('--mx',e.clientX+'px'); d.style.setProperty('--my',e.clientY+'px');},{passive:true});}}catch(e){}
</script>"""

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
<polygon points="20,310 260,410 505,290 270,190" fill="#fff" stroke="#efe5db"/>
<polygon points="95,300 270,372 470,276 300,206" fill="#37302b"/>
<polyline points="95,300 270,372 470,276" fill="none" stroke="#ff7a1a" stroke-width="4"/>
<polygon points="300,70 405,18 405,140 300,195" fill="#ff7a1a"/>
<polygon points="115,120 115,250 235,308 235,178" fill="#fff"/>
<polygon points="235,178 235,308 360,246 360,116" fill="#efe9e3"/>
<polygon points="115,120 235,178 360,116 240,58" fill="#fbf9f6"/>
<polygon points="140,190 140,252 190,276 190,214" fill="#ff7a1a"/>
<text transform="translate(249,211) skewY(-26.5)" font-family="Inter,sans-serif" font-weight="800" font-size="15" fill="#14110f">Smart<tspan fill="#ff6a1a"> Delivery</tspan></text>
<polygon points="150,236 150,262 175,274 175,248" fill="#d9a566"/><polygon points="150,236 175,248 200,236 175,224" fill="#ecc189"/>
<polygon points="320,286 320,330 395,364 395,320" fill="#fff"/><polygon points="395,320 395,364 440,342 440,298" fill="#f1ece6"/>
<polygon points="320,286 395,320 440,298 365,264" fill="#fff"/><polygon points="395,322 440,300 440,314 395,336" fill="#ff7a1a"/>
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
  scene.add(new THREE.HemisphereLight(0xfff4ea, 0xd9c3b0, 0.95));
  var sun = new THREE.DirectionalLight(0xfff0e0, 0.95); sun.position.set(-8, 12, 5); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.camera.left = -14; sun.shadow.camera.right = 14; sun.shadow.camera.top = 14; sun.shadow.camera.bottom = -14;
  sun.shadow.camera.near = 1; sun.shadow.camera.far = 45; sun.shadow.bias = -0.0004; sun.shadow.radius = 4; scene.add(sun);
  var spill = new THREE.PointLight(0xff7a2f, 0.9, 7); spill.position.set(-1.4, 1.4, 1.6); scene.add(spill);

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
  function logo(color){ return tex(512, 256, function(g, w, h){ g.fillStyle = color; g.font = '800 150px ' + FONT; g.textBaseline = 'middle'; g.fillText('smart', 24, 128); var m = g.measureText ? g.measureText('smart').width : 360; g.fillStyle = '#ff6a1a'; g.beginPath(); g.arc(24 + m + 26, 168, 18, 0, 6.3); g.fill(); }); }
  function words(lines, color, size, align){ return tex(512, 256, function(g, w, h){ g.fillStyle = color; g.font = '500 ' + size + 'px ' + FONT; g.textAlign = align || 'left'; g.textBaseline = 'middle';
    lines.forEach(function(l, i){ g.fillText(l, align === 'center' ? w / 2 : 30, h / 2 + (i - (lines.length - 1) / 2) * size * 1.3); }); }); }
  function stripes(vertical){ var t = tex(64, 64, function(g, w, h){ g.fillStyle = '#3b3e44'; g.fillRect(0, 0, w, h); g.fillStyle = '#2a2c30'; if (vertical) g.fillRect(0, 0, 10, h); else g.fillRect(0, 0, w, 10); }); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }
  function ease(x){ x = Math.max(0, Math.min(1, x)); var c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }

  var WH = M(0xf7f4f0), OR = M(0xff7a2f, {emissive: 0xff5a1f, emissiveIntensity: 0.55}), pops = [];
  function pop(o, delay, y){ o.userData.pd = delay; o.userData.py = !!y; pops.push(o); o.scale.set(y ? 1 : 0.001, 0.001, y ? 1 : 0.001); return o; }

  // platform
  var slab = rbox(15, 12, 0.5, 0.9, 0.12, M(0xfaf7f4)); slab.rotation.x = -Math.PI / 2; put(slab, 1, -0.25, 0.3); slab.castShadow = false;
  var slab2 = rbox(15.6, 12.6, 0.4, 1, 0.1, M(0xe9e2db)); slab2.rotation.x = -Math.PI / 2; put(slab2, 1, -0.7, 0.3);
  box(15.05, 0.06, 0.06, OR, 1, -0.12, 6.33); box(0.06, 0.06, 12.05, OR, 8.53, -0.12, 0.3);

  // warehouse
  var wh = new THREE.Group(); wh.position.set(-2.2, 0, -1.8); root.add(wh); pop(wh, 0.2, true);
  var body = rbox(5.4, 3.4, 3.6, 0.5, 0.14, WH); put(body, 0, 1.7, 0, wh);
  box(2.4, 0.1, 1.5, M(0xe2ddd8), 0, 3.42, 0, wh);
  decal(1.9, 0.95, logo('#111'), -1.2, 2.55, 1.83, 0, wh);
  decal(2.0, 1.0, words(['Moves', 'What', 'Matters'], '#8d8b88', 40), 2.72, 1.9, 0.5, Math.PI / 2, wh);
  var frame = rbox(2.2, 2.55, 0.5, 0.2, 0.06, M(0xffffff)); put(frame, 0.8, 1.27, 1.82, wh);
  var door = box(1.8, 2.2, 0.2, OR, 0.8, 1.15, 2.05, wh);
  for (var i = 0; i < 7; i++) box(1.8, 0.035, 0.06, M(0xd9531a), 0.8, 0.35 + i * 0.3, 2.17, wh);
  box(0.62, 0.5, 0.56, M(0xc9985a), 0.35, 0.28, 2.0, wh); box(0.55, 0.45, 0.5, M(0xd8a96a), 1.15, 0.26, 2.05, wh);

  // orange tall panel
  var panel = new THREE.Group(); panel.position.set(0.95, 0, -1.6); root.add(panel); pop(panel, 0.5, true);
  box(0.22, 3.7, 2.5, OR, 0, 1.85, 0, panel); decal(2.2, 1.1, words(['Packages', 'People', 'Possibilities'], '#fff', 34), 0.12, 2.2, 0, Math.PI / 2, panel);

  // conveyor: A along +z at x=-1.4 (from the door), B along +x at z=3.2 (to the van)
  var DARK = M(0x34363a), RAIL = M(0xffffff);
  box(1.1, 0.3, 3.5, DARK, -1.4, 0.15, 1.75); box(5.9, 0.3, 1.1, DARK, 1.55, 0.15, 3.2);
  box(0.07, 0.18, 3.5, RAIL, -0.9, 0.34, 1.75); box(0.07, 0.18, 3.5, RAIL, -1.9, 0.34, 1.75);
  box(5.9, 0.18, 0.07, RAIL, 1.55, 0.34, 2.7); box(5.9, 0.18, 0.07, RAIL, 1.55, 0.34, 3.7);
  box(0.05, 0.05, 3.5, OR, -0.86, 0.45, 1.75); box(5.9, 0.05, 0.05, OR, 1.55, 0.45, 3.74);
  var tA = stripes(false), tB = stripes(true); tA.repeat.set(1, 7); tB.repeat.set(12, 1);
  var pA = new THREE.Mesh(new THREE.PlaneGeometry(0.96, 3.5), new THREE.MeshStandardMaterial({map: tA, roughness: 0.8})); pA.rotation.x = -Math.PI / 2; pA.position.set(-1.4, 0.305, 1.75); pA.receiveShadow = true; root.add(pA);
  var pB = new THREE.Mesh(new THREE.PlaneGeometry(5.9, 0.96), new THREE.MeshStandardMaterial({map: tB, roughness: 0.8})); pB.rotation.x = -Math.PI / 2; pB.position.set(1.55, 0.305, 3.2); pB.receiveShadow = true; root.add(pB);
  var ag = new THREE.Shape(); ag.moveTo(0, 0.16); ag.lineTo(0.2, 0.16); ag.lineTo(0.2, 0.3); ag.lineTo(0.46, 0); ag.lineTo(0.2, -0.3); ag.lineTo(0.2, -0.16); ag.lineTo(0, -0.16); ag.lineTo(0, 0.16);
  var arrows = [];
  for (var a = 0; a < 3; a++){ var ar = new THREE.Mesh(new THREE.ExtrudeGeometry(ag, {depth: 0.04, bevelEnabled: false}), new THREE.MeshBasicMaterial({color: 0xff7a2f, transparent: true})); ar.geometry.rotateX(-Math.PI / 2); ar.rotation.y = -Math.PI / 2; ar.position.set(-1.4, 0.34, 0.9 + a * 0.8); root.add(ar); arrows.push(ar); }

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
  box(0.12, 0.2, 1.25, M(0x25272b), 1.75, 0.55, 0, van); box(0.04, 0.5, 1.2, OR, -1.52, 1.1, 0, van);
  var vl = logo('#111'); decal(1.7, 0.85, vl, -0.35, 1.1, 0.67, 0, van); decal(1.7, 0.85, vl, -0.35, 1.1, -0.67, Math.PI, van);
  var wheels = [];
  [[-0.9, 0.64], [-0.9, -0.64], [1.15, 0.64], [1.15, -0.64]].forEach(function(q){ var w = new THREE.Mesh(new THREE.CylinderGeometry(0.37, 0.37, 0.3, 20), M(0x1c1d20)); w.rotation.x = Math.PI / 2; w.position.set(q[0], 0.37, q[1]); w.castShadow = true; van.add(w);
    var hub = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.32, 14), M(0xf0f0f0)); hub.rotation.x = Math.PI / 2; hub.position.copy(w.position); van.add(hub); wheels.push(w, hub); });
  var glowT = tex(64, 64, function(g){ var r = g.createRadialGradient(32, 32, 0, 32, 32, 32); r.addColorStop(0, 'rgba(255,240,200,1)'); r.addColorStop(1, 'rgba(255,200,120,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); });
  [0.4, -0.4].forEach(function(z){ var s = new THREE.Sprite(new THREE.SpriteMaterial({map: glowT, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false})); s.scale.set(1.1, 1.1, 1); s.position.set(1.85, 0.75, z); van.add(s); box(0.05, 0.16, 0.26, M(0xffffff, {emissive: 0xffffff, emissiveIntensity: 1}), 1.76, 0.75, z, van); });
  var ring = new THREE.Mesh(new THREE.RingGeometry(1.2, 1.35, 40), new THREE.MeshBasicMaterial({color: 0xff7a2f, transparent: true, opacity: 0, side: THREE.DoubleSide})); ring.rotation.x = -Math.PI / 2; ring.position.set(5.65, 0.03, 3.2); root.add(ring);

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
  var mt = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 1.2), new THREE.MeshBasicMaterial({map: tex(512, 170, function(g){ g.fillStyle = '#8d8b88'; g.font = '500 54px ' + FONT; g.textBaseline = 'middle'; g.fillText('More Than Delivery', 14, 70); g.fillStyle = '#ff6a1a'; g.fillRect(16, 128, 56, 7); }), transparent: true}));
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
        st.markdown('<div class="eyebrow" style="margin-top:34px"><i class="live"></i>Delivering a brighter tomorrow</div>'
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
    st.markdown(TICKER, unsafe_allow_html=True)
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
        bars = "".join(f'<div class="bar" style="height:{int(rush(h)*100)}%;animation-delay:{.08*k}s"></div>' for k, h in enumerate(hrs))
        card(f'<div class="name">Rush-hour traffic model</div><div class="lbl">Congestion intensity, 6 AM to 10 PM</div><div class="bars">{bars}</div>', "white", .2)
    with r:
        sw = "".join(f'<span class="sw" style="background:{c}"></span>' for c in ["#ff6a1a", "#14110f", "#22c55e", "#f5b301", "#38bdf8", "#ef4444"])
        card(f'<div class="name">Route colours</div><div class="lbl">Red · yellow · green on the map</div>{sw}', "white", .3)

def traffic():
    st.markdown("## 🗺️ Live Traffic & Delivery Route")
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
    folium.TileLayer("CartoDB dark_matter", name="Dark map").add_to(m)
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
        if not ss.parcels:
            st.info("Manager must load codes first."); return
        done = sum(v["status"] != "Pending" for v in ss.parcels.values())
        st.progress(done / len(ss.parcels), f"{done}/{len(ss.parcels)} delivered")
        maxd = st.slider("Max damaged characters tolerated", 0, 5, 3)
        cam = st.camera_input("Scan parcel QR")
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
try: components.html(SPOT_JS, height=0)
except Exception: pass
{"Home": home, "Live Traffic": traffic, "QR Scanner": qr_tool}[page]()
