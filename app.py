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
.stApp {background:#9fb0a4 !important;}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] {display:none !important;}
.block-container {background:#ececee;border:3px solid #fff;border-radius:30px;box-shadow:0 30px 80px rgba(30,50,40,.28);margin:22px auto 40px;padding:1.1rem 2.2rem 2.6rem !important;max-width:1180px;animation:frame .9s cubic-bezier(.2,.9,.3,1) both;}
@keyframes frame {from{opacity:0;transform:translateY(30px) scale(.98)}to{opacity:1;transform:none}}
@media (max-width:768px){ .block-container{margin:8px;padding:.8rem 1rem 2rem !important;border-radius:22px;} }
@keyframes rise {from{opacity:0;transform:translateY(34px);filter:blur(8px)}to{opacity:1;transform:none;filter:blur(0)}}
@keyframes pulse {0%{box-shadow:0 0 0 0 rgba(47,143,85,.55)}100%{box-shadow:0 0 0 12px rgba(47,143,85,0)}}
/* top navigation */
.nav-brand {font-weight:800;font-size:1.3rem;letter-spacing:-.03em;display:flex;align-items:center;gap:8px;}
.nav-brand i {width:12px;height:12px;border-radius:4px;background:#111;display:inline-block;transform:rotate(45deg);animation:spin 8s linear infinite;}
@keyframes spin {to{transform:rotate(405deg)}}
.st-key-nav div[role="radiogroup"] {justify-content:center;gap:2px;flex-wrap:wrap;}
.st-key-nav div[role="radiogroup"] label {padding:8px 18px;border-radius:999px;cursor:pointer;transition:background .3s, transform .3s;}
.st-key-nav div[role="radiogroup"] label:hover {background:#fff;transform:translateY(-2px);}
.st-key-nav div[role="radiogroup"] label > div:first-child {display:none;}
.st-key-nav div[role="radiogroup"] label p {font-weight:500;font-size:.95rem;}
.st-key-nav div[role="radiogroup"] label:has(input:checked) {background:#fff;box-shadow:0 6px 16px rgba(0,0,0,.08);}
.st-key-nav div[role="radiogroup"] label:has(input:checked) p {font-weight:700;}
.st-key-gs {display:flex;justify-content:flex-end;}
.st-key-gs button {background:#000 !important;padding:.35rem .45rem .35rem 1.3rem !important;}
.st-key-gs button p::after {content:"↗";display:inline-flex;width:28px;height:28px;border-radius:50%;background:#fff;color:#000;align-items:center;justify-content:center;margin-left:12px;transition:transform .45s cubic-bezier(.2,.9,.3,1);}
.st-key-gs button:hover p::after {transform:rotate(45deg) scale(1.1);}
/* hero */
.hero-wrap {text-align:center;max-width:880px;margin:34px auto 6px;}
.badge {display:inline-flex;align-items:center;gap:9px;background:#dfeadb;color:#27482f;padding:7px 18px;border-radius:999px;font-size:.78rem;font-weight:600;animation:rise .8s both;}
.badge i {width:8px;height:8px;border-radius:50%;background:#2f8f55;animation:pulse 1.8s infinite;}
.h1x {font-size:clamp(2rem,4.8vw,3.5rem);font-weight:800;line-height:1.08;letter-spacing:-.035em;margin:20px 0 12px;color:#111;}
.h1x span {display:inline-block;margin:0 .12em;animation:rise .9s cubic-bezier(.2,.9,.3,1) both;}
.h1x span.g {color:#2f8f55;}
.sub {color:#444;max-width:560px;margin:0 auto 20px;font-size:1rem;animation:rise 1s .6s both;}
/* restyle existing pieces: white cards, black + green accents */
.clay {border-color:#e1e1e4;box-shadow:0 8px 24px rgba(0,0,0,.06);}
.clay {animation-fill-mode:backwards;}
.clay:hover {border-color:#2f8f55;box-shadow:0 22px 46px rgba(47,143,85,.2);}
.tile {background:linear-gradient(135deg,#2b2d31,#000);box-shadow:0 8px 20px rgba(0,0,0,.28);}
.bar {background:linear-gradient(180deg,#7ccb96,#2f8f55);}
.year {color:#2f8f55;}
.stats {justify-content:center;} .stats div {border-color:#cfcfd3;}
[data-testid="stForm"] {border-color:#e1e1e4;box-shadow:0 14px 34px rgba(0,0,0,.1);}
[data-testid="stForm"] button {background:#000;box-shadow:0 10px 22px rgba(0,0,0,.3);}
[data-testid="stForm"] button:hover {background:#2f8f55;}
iframe {border-radius:22px;}
@supports (animation-timeline: view()) { .clay {animation:up linear both;animation-timeline:view();animation-range:entry 0% cover 28%;animation-fill-mode:backwards;} }
@media (prefers-reduced-motion: reduce){ *{animation-duration:.01s !important;transition-duration:.01s !important;} }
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
html,body{margin:0;height:100%;background:transparent;overflow:hidden;font-family:Inter,system-ui,sans-serif}
#c{position:absolute;inset:0;width:100%;height:100%;animation:in 1.4s ease both;
-webkit-mask-image:radial-gradient(ellipse 62% 70% at 50% 58%,#000 60%,transparent 100%);mask-image:radial-gradient(ellipse 62% 70% at 50% 58%,#000 60%,transparent 100%)}
@keyframes in{from{opacity:0}to{opacity:1}}
.av{position:absolute;left:16px;bottom:14px;display:flex;align-items:center;background:rgba(255,255,255,.8);backdrop-filter:blur(8px);padding:6px 16px 6px 8px;border-radius:999px;font-size:13px;color:#111;box-shadow:0 8px 20px rgba(0,0,0,.08)}
.av span{display:flex;margin-right:10px}
.av b{width:26px;height:26px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-size:11px;margin-right:-8px;border:2px solid #fff}
.fb{display:none;position:absolute;inset:0;align-items:center;justify-content:center;color:#555}
</style></head><body><canvas id="c"></canvas><div class="fb" id="fb">3D preview needs WebGL</div>
<div class="av"><span><b style="background:#111">P</b><b style="background:#2f8f55">M</b><b style="background:#ff7a2f">V</b><b style="background:#4b6cb7">P</b><b style="background:#8e44ad">P</b></span>5 team members</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
function startScene(THREE, canvas, opts){
  opts = opts || {};
  var reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var SP = reduce ? 0.3 : 1;
  var renderer = new (opts.Renderer || THREE.WebGLRenderer)({canvas: canvas, antialias: true, alpha: true});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  var scene = new THREE.Scene();
  var cam = new THREE.PerspectiveCamera(32, 2, 0.1, 100);
  var root = new THREE.Group(); scene.add(root);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x9db89a, 0.95));
  var sun = new THREE.DirectionalLight(0xffffff, 0.85); sun.position.set(6, 10, 8); scene.add(sun);
  function M(c){ return new THREE.MeshStandardMaterial({color: c, roughness: 0.9, metalness: 0, flatShading: true}); }
  function rng(a){ return function(){ a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  var rand = rng(7);
  var BASE = -0.5;
  function hillY(x, z){ return BASE + 0.38 * Math.sqrt(Math.max(0, 25 - x * x - z * z)); }

  // ground, hill, road
  var ground = new THREE.Mesh(new THREE.CircleGeometry(8.4, 64), M(0xcfe6c9)); ground.rotation.x = -Math.PI / 2; ground.position.y = BASE - 0.01; root.add(ground);
  var hill = new THREE.Mesh(new THREE.SphereGeometry(5, 40, 18), M(0x6fb05a)); hill.scale.set(1, 0.38, 1); hill.position.y = BASE; root.add(hill);
  var road = new THREE.Mesh(new THREE.RingGeometry(5.75, 6.65, 64), M(0x585d66)); road.rotation.x = -Math.PI / 2; road.position.y = BASE + 0.005; root.add(road);
  var line = new THREE.Mesh(new THREE.RingGeometry(6.17, 6.23, 64), M(0xf4f1e6)); line.rotation.x = -Math.PI / 2; line.position.y = BASE + 0.01; root.add(line);

  // houses
  var houses = [];
  function house(x, z, wall, roof, ry){
    var g = new THREE.Group();
    var b = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.8, 0.9), M(wall)); b.position.y = 0.4; g.add(b);
    var r = new THREE.Mesh(new THREE.ConeGeometry(0.95, 0.6, 4), M(roof)); r.rotation.y = Math.PI / 4; r.scale.z = 0.85; r.position.y = 1.1; g.add(r);
    for (var i = -1; i <= 1; i += 2){ var w = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.22, 0.02), M(0xffd36b)); w.position.set(i * 0.3, 0.5, 0.46); g.add(w); }
    g.position.set(x, hillY(x, z) - 0.05, z); g.rotation.y = ry; root.add(g); houses.push(g); return g;
  }
  house(-1.35, 0.5, 0xe9e4d6, 0x7a8590, 0.35);
  house(0.15, 1.1, 0xd7dbd2, 0x445463, -0.15);
  house(1.55, 0.2, 0xefe7d3, 0x6a7a84, -0.4);

  // trees
  var greens = [0x5ba04a, 0x4a9141, 0x6dae55, 0x3f8a45], trees = [];
  var tg = new THREE.CylinderGeometry(0.04, 0.06, 0.28, 6), cg = new THREE.IcosahedronGeometry(0.34, 1), trunkM = M(0x7a5a3a);
  function tree(x, y, z, s){
    var g = new THREE.Group();
    var t = new THREE.Mesh(tg, trunkM); t.position.y = 0.14; g.add(t);
    var c = new THREE.Mesh(cg, M(greens[Math.floor(rand() * greens.length)])); c.position.y = 0.55; c.scale.set(1, 1.15, 1); g.add(c);
    g.position.set(x, y, z); g.scale.setScalar(s); g.userData.ph = rand() * 6.28; root.add(g); trees.push(g);
  }
  var n = 0, guard = 0;
  while (n < 44 && guard++ < 600){
    var a = rand() * 6.283, r = 1.7 + rand() * 3.0, x = Math.cos(a) * r, z = Math.sin(a) * r, ok = true;
    for (var i = 0; i < houses.length; i++){ var dx = houses[i].position.x - x, dz = houses[i].position.z - z; if (dx * dx + dz * dz < 1.1) ok = false; }
    if (ok){ tree(x, hillY(x, z) - 0.04, z, 0.7 + rand() * 0.7); n++; }
  }
  for (var k = 0; k < 10; k++){ var a2 = rand() * 6.283, r2 = 7.0 + rand() * 1.0; tree(Math.cos(a2) * r2, BASE, Math.sin(a2) * r2, 0.9 + rand() * 0.6); }

  // wind turbines
  var rotors = [];
  function turbine(x, z, h, onHill){
    var g = new THREE.Group(), white = M(0xf4f6f5);
    var tw = new THREE.Mesh(new THREE.CylinderGeometry(0.035 * h / 3, 0.075 * h / 3, h, 10), white); tw.position.y = h / 2; g.add(tw);
    var na = new THREE.Mesh(new THREE.BoxGeometry(0.2 * h / 3, 0.15 * h / 3, 0.3 * h / 3), white); na.position.y = h; g.add(na);
    var rotor = new THREE.Group(); rotor.position.set(0, h, 0.2 * h / 3); g.add(rotor);
    for (var i = 0; i < 3; i++){
      var bg = new THREE.BoxGeometry(0.06 * h / 3, h * 0.36, 0.012); bg.translate(0, h * 0.18, 0);
      var bl = new THREE.Mesh(bg, white); bl.rotation.z = i * 2.0944; rotor.add(bl);
    }
    var hub = new THREE.Mesh(new THREE.SphereGeometry(0.06 * h / 3, 8, 6), white); rotor.add(hub);
    g.position.set(x, onHill ? hillY(x, z) - 0.05 : BASE, z); root.add(g); rotors.push({r: rotor, s: 0.6 + rand() * 0.8});
  }
  turbine(-3.9, -3.2, 4.6); turbine(3.6, -2.6, 4.0); turbine(0.3, -4.6, 5.6); turbine(-6.2, -0.8, 3.6); turbine(6.3, -1.2, 3.4); turbine(2.7, -1.3, 2.3, true);

  // delivery van (front = +z so lookAt works)
  var van = new THREE.Group();
  var cargo = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.36, 0.62), M(0xff7a2f)); cargo.position.set(0, 0.26, -0.1); van.add(cargo);
  var cab = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.28, 0.24), M(0x16181b)); cab.position.set(0, 0.22, 0.33); van.add(cab);
  var wheels = [];
  [[-0.19, -0.2], [0.19, -0.2], [-0.19, 0.3], [0.19, 0.3]].forEach(function(p){
    var w = new THREE.Mesh(new THREE.CylinderGeometry(0.085, 0.085, 0.06, 12), M(0x111111)); w.rotation.z = Math.PI / 2; w.position.set(p[0], 0.085, p[1]); van.add(w); wheels.push(w);
  });
  van.scale.setScalar(1.25); root.add(van);

  // drone with parcel
  var drone = new THREE.Group(), props = [];
  var body = new THREE.Mesh(new THREE.BoxGeometry(0.36, 0.09, 0.36), M(0x1a1c1f)); drone.add(body);
  [[-0.26, -0.26], [0.26, -0.26], [-0.26, 0.26], [0.26, 0.26]].forEach(function(p){
    var arm = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.03, 0.04), M(0x1a1c1f)); arm.position.set(p[0], 0.04, p[1]); drone.add(arm);
    var pr = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.012, 0.05), M(0xdddddd)); pr.position.set(p[0], 0.08, p[1]); drone.add(pr); props.push(pr);
  });
  var rope = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.2, 4), M(0x333333)); rope.position.y = -0.14; drone.add(rope);
  var pkg = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.2, 0.22), M(0xff7a2f)); pkg.position.y = -0.34; drone.add(pkg);
  var tape = new THREE.Mesh(new THREE.BoxGeometry(0.225, 0.04, 0.225), M(0xfff1e0)); tape.position.y = -0.34; drone.add(tape);
  drone.scale.setScalar(1.5); root.add(drone);

  // map pins above the houses
  var pins = [];
  houses.forEach(function(h, i){
    var g = new THREE.Group();
    var c = new THREE.Mesh(new THREE.ConeGeometry(0.13, 0.34, 14), M(0xff5a1f)); c.rotation.x = Math.PI; c.position.y = 0.17; g.add(c);
    var s = new THREE.Mesh(new THREE.SphereGeometry(0.15, 14, 10), M(0xff5a1f)); s.position.y = 0.42; g.add(s);
    var d = new THREE.Mesh(new THREE.SphereGeometry(0.06, 8, 6), M(0xffffff)); d.position.set(0, 0.42, 0.12); g.add(d);
    g.position.set(h.position.x, h.position.y + 1.55, h.position.z); g.userData.ph = i * 2; root.add(g); pins.push(g);
  });

  // clouds
  var clouds = [];
  for (var q = 0; q < 6; q++){
    var cg2 = new THREE.Group(), cm = new THREE.MeshStandardMaterial({color: 0xffffff, roughness: 1, transparent: true, opacity: 0.92});
    for (var j = 0; j < 4; j++){ var sp = new THREE.Mesh(new THREE.SphereGeometry(0.35 + rand() * 0.25, 10, 8), cm); sp.position.set(j * 0.45 - 0.7, rand() * 0.2, rand() * 0.2); cg2.add(sp); }
    cg2.position.set(-9 + q * 3.4, 5.6 + rand() * 1.8, -3 - rand() * 3); cg2.userData.sp = 0.12 + rand() * 0.12; root.add(cg2); clouds.push(cg2);
  }

  // sizing + pointer parallax
  var px = 0, py = 0, cx = 0, cy = 0;
  function resize(){
    var w = canvas.clientWidth || 900, h = canvas.clientHeight || 430, a = w / h;
    renderer.setSize(w, h, false); cam.aspect = a;
    cam.userData = {d: Math.max(13, Math.min(30, 19 / (0.5735 * a)))}; cam.updateProjectionMatrix();
  }
  resize();
  if (window.addEventListener){
    window.addEventListener('resize', resize);
    window.addEventListener('pointermove', function(e){ px = e.clientX / window.innerWidth - 0.5; py = e.clientY / window.innerHeight - 0.5; });
  }

  var R = 6.2;
  function tick(t){
    var s = t * SP, intro = Math.min(1, t / 1.6), e = 1 - Math.pow(1 - intro, 3);
    root.scale.setScalar(0.55 + 0.45 * e); root.position.y = (1 - e) * -1.5;
    cx += (px - cx) * 0.05; cy += (py - cy) * 0.05;
    root.rotation.y = (reduce ? 0 : Math.sin(s * 0.18) * 0.32) + cx * 0.55 + (1 - e) * 0.9;
    var d = cam.userData.d;
    cam.position.set(cx * 1.2, 4.2 + d * 0.06 - cy * 1.2, d); cam.lookAt(0, 1.0, 0);
    rotors.forEach(function(r){ r.r.rotation.z += 0.02 * r.s * SP + 0.012 * SP; });
    trees.forEach(function(g){ g.rotation.z = Math.sin(s * 1.3 + g.userData.ph) * 0.05; });
    var a = s * 0.42, nx = Math.cos(a + 0.02) * R, nz = Math.sin(a + 0.02) * R;
    van.position.set(Math.cos(a) * R, BASE + 0.01 + Math.abs(Math.sin(s * 9)) * 0.012, Math.sin(a) * R); van.lookAt(nx, van.position.y, nz);
    wheels.forEach(function(w){ w.rotation.x = s * 12; });
    var da = s * 0.55;
    drone.position.set(Math.sin(da) * 3.6, 3.0 + Math.sin(s * 1.4) * 0.25, Math.cos(da * 2) * 1.4 + 1.2);
    drone.rotation.z = Math.cos(da) * -0.14; drone.rotation.x = Math.sin(da * 2) * 0.06; pkg.rotation.y = s * 0.6;
    props.forEach(function(p){ p.rotation.y += 0.9 * SP; });
    pins.forEach(function(p){ p.position.y = p.userData.base || (p.userData.base = p.position.y); p.position.y = p.userData.base + Math.sin(s * 2 + p.userData.ph) * 0.1; p.rotation.y = s * 1.2; });
    clouds.forEach(function(c){ c.position.x += c.userData.sp * 0.016 * SP; if (c.position.x > 10) c.position.x = -10; });
    renderer.render(scene, cam);
  }
  var clock = 0;
  if (!opts.manual){
    var last = performance.now();
    (function loop(now){ clock += Math.min(0.05, (now - last) / 1000); last = now; tick(clock); requestAnimationFrame(loop); })(last);
  }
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
    words = [("Your", ""), ("Parcel,", ""), ("Your", ""), ("Route,", ""), ("Your", ""), ("Smart", "g"), ("Delivery", "g")]
    h1 = "".join(f'<span class="{c}" style="animation-delay:{.25 + .1 * i}s">{w}</span>' for i, (w, c) in enumerate(words))
    st.markdown('<div class="hero-wrap"><div class="badge"><i></i>Live traffic · Multi-drop routes · Damage-proof QR</div>'
                f'<h1 class="h1x">{h1}</h1>'
                '<p class="sub">Fast, reliable and smart delivery - live traffic routing, multi-drop planning and damage-proof QR scanning, all powered by maths.</p></div>', unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 2.4, 1])
    with mid:
        with st.form("quick"):
            c1, c2, c3 = st.columns([1, 1, .3])
            c1.selectbox("p", names, index=None, placeholder="📦 Pickup location", key="pk", label_visibility="collapsed")
            c2.selectbox("d", names[1:], index=None, placeholder="Delivery location", key="dl", label_visibility="collapsed")
            c3.form_submit_button("→", on_click=go)
    embed(SCENE_HTML, 450)
    st.markdown('<div class="stats"><div><b>5</b><span class="lbl">Team members</span></div><div><b>3</b><span class="lbl">Smart modules</span></div><div><b>24/7</b><span class="lbl">Live routing</span></div></div>', unsafe_allow_html=True)
    a, b = st.columns(2)
    with a: card('<div class="college">BGS College of Engineering and Technology</div>', "c3")
    with b: card('<div class="year">🎓 1st Year</div>', "c4", .1)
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
def _get_started(): st.session_state.page = "Live Traffic"
with st.container(key="nav"):
    n1, n2, n3 = st.columns([1.2, 2.8, 1.2], vertical_alignment="center")
    n1.markdown('<div class="nav-brand"><i></i>Smart Delivery</div>', unsafe_allow_html=True)
    n2.radio("nav", ["Home", "Live Traffic", "QR Scanner"], key="page", horizontal=True, label_visibility="collapsed")
    n3.button("Get Started", key="gs", on_click=_get_started)
page = st.session_state.page
{"Home": home, "Live Traffic": traffic, "QR Scanner": qr_tool}[page]()
