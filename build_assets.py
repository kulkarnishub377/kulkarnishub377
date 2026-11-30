"""Generates the section SVGs for the profile README (HUD theme).
Run:  python build_assets.py   ->  writes assets/*.svg
hero.svg, terminal.svg and pipeline.svg are hand-authored; this builds the rest.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

BG, BG2, LINE = "#070b1a", "#0b1630", "#1b3358"
CY, GR, GD, TX, MUTE = "#00b4d8", "#00ff9c", "#ffd166", "#e6f1ff", "#6f8db3"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'Consolas','Courier New',monospace"


def wrap(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}"><defs>'
            f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/>'
            f'<stop offset="1" stop-color="{GR}"/></linearGradient></defs>{body}</svg>')


def save(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")


# ---------- section headers ----------
def header(slug, idx, title, tag):
    w, h = 1000, 70
    b = f'''
<rect width="{w}" height="{h}" fill="{BG}" rx="10"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="none" stroke="{LINE}"/>
<path d="M14 24V14h10M{w-14} 24V14h-10M14 {h-24}v10h10M{w-14} {h-24}v10h-10" fill="none" stroke="{CY}" stroke-width="2"/>
<text x="44" y="30" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{MUTE}">{idx} // {escape(tag)}</text>
<text x="44" y="56" font-family="{SANS}" font-size="26" font-weight="800" fill="{TX}">{escape(title)}</text>
<rect x="{w-250}" y="34" width="200" height="2" fill="{LINE}"/>
<rect x="{w-250}" y="34" width="46" height="2" fill="url(#g)">
  <animate attributeName="x" values="{w-250};{w-96};{w-250}" dur="3.6s" repeatCount="indefinite"/></rect>
<circle cx="{w-30}" cy="35" r="4.5" fill="{GR}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>'''
    save(f"h-{slug}.svg", wrap(w, h + 14, b, title))


for slug, idx, title, tag in [
    ("about", "01", "About me", "WHOAMI"),
    ("impact", "02", "Impact in numbers", "METRICS"),
    ("build", "03", "What I build", "PIPELINE"),
    ("stack", "04", "Tech stack", "TOOLCHAIN"),
    ("projects", "05", "Featured projects", "DEPLOYED"),
    ("experience", "06", "Experience", "CURRENT ROLE"),
    ("awards", "07", "Awards and certifications", "RECOGNITION"),
    ("writing", "08", "Latest writing", "LOGS"),
    ("analytics", "09", "GitHub analytics", "TELEMETRY"),
    ("connect", "10", "Let's connect", "CONTACT"),
]:
    header(slug, idx, title, tag)

# ---------- stats ----------
STATS = [
    ("50K+", "vehicles read a day", "~100 km highway corridor", GR),
    ("12 : 1", "cameras per GPU", "every detector on, RTX 5060 Ti", CY),
    ("126 ms", "detect + track", "median per frame, Jetson Orin Nano", CY),
    ("<150 ms", "operator alert", "SSE / Socket.IO dashboard", GR),
    ("90%+", "ANPR accuracy", "in production, PP-OCRv4", GD),
    ("150K+", "re-ID queries a day", "under 100 ms each, FAISS IVF", CY),
    ("30x", "faster retrieval", "brute force to FAISS IVF", GR),
    ("26", "streams on one GPU", "TMCS incident detection", CY),
    ("2,400+", "automated tests", "VIDS 2,100+ and TMCS 360", GD),
    ("141K", "Google clicks", "MHADA Explorer, 3 months", GR),
]
cw, ch, gap = 184, 112, 20
body = ""
for i, (big, lab, sub, col) in enumerate(STATS):
    x = (i % 5) * (cw + gap)
    y = (i // 5) * (ch + gap)
    d = i * 0.12
    body += f'''
<g transform="translate({x} {y})" opacity="0">
  <animate attributeName="opacity" from="0" to="1" begin="{d}s" dur=".6s" fill="freeze"/>
  <rect width="{cw}" height="{ch}" rx="10" fill="{BG2}" stroke="{LINE}"/>
  <rect width="4" height="{ch}" rx="2" fill="{col}"/>
  <text x="20" y="48" font-family="{SANS}" font-size="32" font-weight="800" fill="{col}">{escape(big)}</text>
  <text x="20" y="72" font-family="{SANS}" font-size="14" font-weight="700" fill="{TX}">{escape(lab)}</text>
  <text x="20" y="92" font-family="{SANS}" font-size="11" fill="{MUTE}">{escape(sub)}</text>
</g>'''
save("stats.svg", wrap(1000, ch * 2 + gap, body, "Key impact numbers"))

# ---------- stack ----------
STACK = [
    ("COMPUTER VISION", GR, ["YOLOv5/v8/11", "RT-DETR", "ByteTrack", "Kalman", "OSNet re-ID", "PaddleOCR", "OpenCV", "ANPR"]),
    ("INFERENCE + EDGE", CY, ["TensorRT FP16", "ONNX Runtime", "CUDA", "NVIDIA Jetson", "GStreamer", "RTSP / ONVIF", "MediaMTX"]),
    ("GENAI + AGENTS", GD, ["RAG", "LangChain", "LangGraph", "Google ADK", "FAISS", "Qdrant", "BM25 + RRF", "Ollama", "Gemini"]),
    ("BACKEND + DATA", "#a78bfa", ["Python", "FastAPI", "Django / DRF", "Flask", "asyncio", "WebSockets", "PostgreSQL", "Redis"]),
    ("MLOPS + CLOUD", "#ff7aa2", ["Docker", "systemd", "CI/CD", "pytest", "GCP / Vertex AI", "AWS", "Azure"]),
]
row_h, body, y = 62, "", 0
for name, col, items in STACK:
    body += (f'<g transform="translate(0 {y})"><rect width="1000" height="{row_h-10}" rx="10" fill="{BG2}" stroke="{LINE}"/>'
             f'<rect width="4" height="{row_h-10}" rx="2" fill="{col}"/>'
             f'<text x="22" y="{(row_h-10)/2+4}" font-family="{MONO}" font-size="12" letter-spacing="2" font-weight="700" fill="{col}">{name}</text>')
    x = 220
    for it in items:
        w = len(it) * 7.4 + 24
        body += (f'<g transform="translate({x:.0f} 10)"><rect width="{w:.0f}" height="30" rx="15" fill="{BG}" stroke="{col}" stroke-opacity=".55"/>'
                 f'<text x="{w/2:.0f}" y="20" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{TX}">{escape(it)}</text></g>')
        x += w + 8
    assert x < 1000, name
    body += "</g>"
    y += row_h
save("stack.svg", wrap(1000, y - 10, body, "Tech stack by area"))

# ---------- experience (current role only) ----------
TILES = [
    ("VIDS", GR, ["Edge AI highway enforcement", "50K+ vehicles a day, 90%+ ANPR", "12 cameras on one RTX GPU"]),
    ("TMCS", CY, ["NHAI ATMS-aligned incidents", "26 streams on one GPU server", "Write-once SHA-256 evidence"]),
    ("VEHICLE RE-ID", GD, ["OSNet + FAISS IVF search", "150K+ queries a day", "Under 100 ms, 30x faster"]),
    ("QUALITY + DEPLOY", "#a78bfa", ["2,400+ automated tests", "Docker + systemd rollout", "Jetson and Linux GPU servers"]),
]
body = f'''
<rect width="1000" height="300" rx="14" fill="{BG}"/>
<rect x=".5" y=".5" width="999" height="299" rx="14" fill="none" stroke="{LINE}"/>
<rect width="5" height="300" rx="2" fill="url(#g)"/>
<text x="36" y="46" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{GR}">AUG 2025 - PRESENT</text>
<circle cx="236" cy="42" r="4" fill="{GR}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="36" y="84" font-family="{SANS}" font-size="30" font-weight="800" fill="{TX}">Software Engineer, AI/ML</text>
<text x="36" y="112" font-family="{SANS}" font-size="16" fill="{CY}">Arya Omnitalk Wireless Solutions (Arvind Group) · Pune, India</text>
<text x="964" y="84" text-anchor="end" font-family="{SANS}" font-size="13" fill="{MUTE}">Intelligent Transportation Systems</text>
<text x="964" y="106" text-anchor="end" font-family="{SANS}" font-size="13" fill="{MUTE}">Computer vision · Edge AI · Backend</text>'''
tw, gap = 217, 20
for i, (name, col, lines) in enumerate(TILES):
    x = 36 + i * (tw + gap) - (0 if i == 0 else 0)
    body += f'''
<g transform="translate({x} 140)">
  <rect width="{tw}" height="130" rx="10" fill="{BG2}" stroke="{LINE}"/>
  <rect width="{tw}" height="3" rx="1.5" fill="{col}"/>
  <text x="16" y="32" font-family="{MONO}" font-size="12" letter-spacing="2" font-weight="700" fill="{col}">{name}</text>
  <text x="16" y="62" font-family="{SANS}" font-size="12.5" fill="{TX}">{escape(lines[0])}</text>
  <text x="16" y="86" font-family="{SANS}" font-size="12.5" fill="{TX}">{escape(lines[1])}</text>
  <text x="16" y="110" font-family="{SANS}" font-size="12.5" fill="{TX}">{escape(lines[2])}</text>
</g>'''
save("experience.svg", wrap(1000, 300, body, "Current role: Software Engineer AI/ML at Arya Omnitalk"))

# ---------- footer ----------
body = f'''
<rect width="1000" height="150" rx="14" fill="{BG}"/>
<rect x=".5" y=".5" width="999" height="149" rx="14" fill="none" stroke="{LINE}"/>
<rect x="0" y="146" width="120" height="3" rx="1.5" fill="url(#g)">
  <animate attributeName="x" values="0;880;0" dur="6s" repeatCount="indefinite"/></rect>
<text x="500" y="58" text-anchor="middle" font-family="{SANS}" font-size="28" font-weight="800" fill="{TX}">Real-time vision. Real hardware. Real roads.</text>
<text x="500" y="90" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{MUTE}">Building AI systems from models to production.</text>
<text x="500" y="124" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{GR}">&gt; STATUS: OPEN TO COMPUTER VISION AND EDGE AI ROLES_</text>'''
save("footer.svg", wrap(1000, 150, body, "Footer"))

# =====================================================================
#  Card components (each card is its own SVG so the README can link it)
# =====================================================================
PU, PK, SOFT = "#a78bfa", "#ff7aa2", "#b8c7dc"


def wrap_text(text, max_w, size, factor=0.55):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) * size * factor > max_w and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, size, lh, fill, weight=400, family=SANS):
    return "".join(
        f'<text x="{x}" y="{y + i * lh}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(l)}</text>' for i, l in enumerate(lines))


def chip(x, y, label, col, size=11, h=24, mono=False, filled=False):
    w = len(label) * size * (0.62 if mono else 0.58) + 20
    fam = MONO if mono else SANS
    fill = col if filled else BG
    tcol = BG if filled else TX
    return (w, f'<g transform="translate({x:.0f} {y})"><rect width="{w:.0f}" height="{h}" rx="{h/2}" fill="{fill}" '
               f'stroke="{col}" stroke-opacity=".6"/><text x="{w/2:.0f}" y="{h/2 + size*0.36:.1f}" text-anchor="middle" '
               f'font-family="{fam}" font-size="{size}" font-weight="700" letter-spacing="{1 if mono else 0}" fill="{tcol}">{escape(label)}</text></g>')


def chips_row(x, y, items, col, limit_x, size=11):
    out = ""
    for it in items:
        w, s = chip(x, y, it, col, size)
        assert x + w <= limit_x, f"chip overflow: {it}"
        out += s
        x += w + 6
    return out


def frame(w, h, col):
    return (f'<rect width="{w}" height="{h}" rx="12" fill="{BG2}"/>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="none" stroke="{LINE}"/>'
            f'<rect x="20" y="0" width="{w-40}" height="3" rx="1.5" fill="{col}"/>'
            f'<path d="M{w-22} {h-10}h12v-12" fill="none" stroke="{col}" stroke-width="2" opacity=".8"/>')


def stat_box(x, y, w, h, big, label, col):
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="8" fill="{BG}" stroke="{LINE}"/>'
            f'<text x="12" y="{h/2 + 2}" font-family="{SANS}" font-size="20" font-weight="800" fill="{col}">{escape(big)}</text>'
            f'<text x="12" y="{h/2 + 20}" font-family="{SANS}" font-size="11" fill="{MUTE}">{escape(label)}</text></g>')


# ---------- terminal (lines type in once and stay) ----------
TERM = [
    ("whoami", [("Shubham Kulkarni · AI/ML Engineer @ Arya Omnitalk (Arvind Group), Pune", CY)]),
    ("cat stack.txt", [("python  yolo  rt-detr  bytetrack  tensorrt  cuda  jetson  fastapi  faiss  langgraph", GD)]),
    ("./vids --status", [("[ OK ] ", GR), ("50K+ vehicles/day · 12 cams on 1 GPU · 126 ms median · alerts < 150 ms", "#c9d6e8")]),
    ("git log --awards --oneline", [("a1b2c3d ", GD), ("AIR 1 · Smart India Hackathon 2023 (team lead)", "#c9d6e8")]),
    ("echo $STATUS", [("open to computer vision and edge AI roles", PK)]),
]
body = (f'<rect width="1000" height="392" rx="12" fill="{BG}"/>'
        f'<rect x=".5" y=".5" width="999" height="391" rx="12" fill="none" stroke="#24406e"/>'
        f'<path d="M0 12a12 12 0 0 1 12-12h976a12 12 0 0 1 12 12v22H0z" fill="#151d36"/>'
        '<circle cx="26" cy="17" r="6" fill="#ff5f56"/><circle cx="48" cy="17" r="6" fill="#ffbd2e"/><circle cx="70" cy="17" r="6" fill="#27c93f"/>'
        f'<text x="500" y="22" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTE}">shubham@jetson-orin: ~</text>')
y = 68
for i, (cmd, out) in enumerate(TERM):
    t0 = 0.2 + i * 0.5
    body += (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t0:.2f}s" dur=".15s" fill="freeze"/>'
             f'<text x="28" y="{y}" font-family="{MONO}" font-size="16"><tspan fill="{GR}">$</tspan><tspan fill="{TX}"> {escape(cmd)}</tspan></text></g>')
    spans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in out)
    body += (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t0 + 0.25:.2f}s" dur=".15s" fill="freeze"/>'
             f'<text x="28" y="{y + 24}" font-family="{MONO}" font-size="16">{spans}</text></g>')
    y += 60
body += (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{0.2 + len(TERM) * 0.5:.1f}s" dur=".1s" fill="freeze"/>'
         f'<text x="28" y="{y}" font-family="{MONO}" font-size="16" fill="{GR}">$</text>'
         f'<rect x="46" y="{y - 14}" width="9" height="17" fill="{GR}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></g>')
save("terminal.svg", wrap(1000, 392, body, "Terminal card: whoami, stack, VIDS status, awards, availability"))

# ---------- about ----------
BIO = ("I build production computer vision and edge AI for Indian national highways at Arya Omnitalk "
       "(Arvind Group), Pune. I own the whole path: model training, TensorRT optimisation, real-time "
       "inference, backend services, dashboards and deployment on NVIDIA Jetson and GPU servers. "
       "On the side I build RAG and agent applications.")
FOCUS = [("NOW BUILDING", "VIDS · TMCS · vehicle re-ID", GR), ("SPECIALTY", "Real-time CV on edge hardware", CY),
         ("EXPLORING", "LangGraph agents · Google ADK", GD), ("BASED IN", "Pune, India", PK)]
lines = wrap_text(BIO, 540, 15.5)
body = frame(1000, 250, CY)
body += f'<text x="36" y="48" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{MUTE}">PROFILE</text>'
body += text_block(36, 84, lines, 15.5, 27, SOFT)
body += f'<rect x="616" y="28" width="1" height="194" fill="{LINE}"/>'
for i, (k, v, c) in enumerate(FOCUS):
    yy = 50 + i * 48
    body += (f'<circle cx="648" cy="{yy - 4}" r="4" fill="{c}"/>'
             f'<text x="664" y="{yy}" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{c}">{k}</text>'
             f'<text x="664" y="{yy + 20}" font-family="{SANS}" font-size="15" font-weight="600" fill="{TX}">{escape(v)}</text>')
save("about.svg", wrap(1000, 250, body, "About: " + BIO))

PATHS = [
    ("path-hiring", "I'M HIRING", "Read the VIDS case study", "What I built, the numbers, and what broke.", GR),
    ("path-engineer", "I'M AN ENGINEER", "12 cameras, one GPU", "The profiling story behind the scale-up.", CY),
    ("path-build", "LET'S BUILD", "Email me", "A hard real-time vision problem? Let's talk.", PK),
]
for slug, k, title, sub, c in PATHS:
    b = frame(330, 130, c)
    b += f'<text x="22" y="38" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{c}">{k}</text>'
    b += f'<text x="22" y="72" font-family="{SANS}" font-size="19" font-weight="800" fill="{TX}">{escape(title)}</text>'
    b += f'<text x="22" y="100" font-family="{SANS}" font-size="13" fill="{MUTE}">{escape(sub)}</text>'
    b += f'<text x="300" y="72" text-anchor="end" font-family="{SANS}" font-size="22" font-weight="700" fill="{c}">&#8594;</text>'
    save(f"{slug}.svg", wrap(330, 130, b, f"{k}: {title}"))

# ---------- production project cards ----------
PROD = [
    ("p-vids", "VIDS", "Edge AI highway enforcement",
     "Records every passing vehicle plus 16 violation and incident types: helmet, triple riding, seatbelt, speed, wrong-way and lane rules.",
     [("50K+", "vehicles / day"), ("90%+", "ANPR accuracy"), ("7", "models / node")],
     ["TensorRT", "YOLO", "ByteTrack", "PaddleOCR", "FastAPI"], GR),
    ("p-tmcs", "TMCS", "Highway incident detection",
     "Turns existing PTZ cameras into automatic incident detectors aligned with NHAI ATMS standards, with night-glare filtering and PTZ-aware zones.",
     [("26", "streams / GPU"), ("7", "incident rules"), ("SHA-256", "evidence")],
     ["YOLO", "RT-DETR", "Tracking", "PostgreSQL", "Docker"], CY),
]
for slug, title, sub, desc, stats, tech, c in PROD:
    W, H = 490, 320
    b = frame(W, H, c)
    _, s = chip(22, 20, "PRODUCTION · ARYA OMNITALK", c, 10, 22, mono=True)
    b += s
    b += f'<text x="22" y="84" font-family="{SANS}" font-size="32" font-weight="800" fill="{TX}">{title}</text>'
    b += f'<text x="22" y="110" font-family="{SANS}" font-size="15" font-weight="600" fill="{c}">{escape(sub)}</text>'
    dl = wrap_text(desc, 440, 13.5)
    assert len(dl) <= 3, slug
    b += text_block(22, 142, dl, 13.5, 21, SOFT)
    for i, (big, lab) in enumerate(stats):
        b += stat_box(22 + i * 150, 206, 140, 56, big, lab, c)
    b += chips_row(22, 278, tech, c, W - 30)
    save(f"{slug}.svg", wrap(W, H, b, f"{title}: {desc}"))

# Re-ID wide card
W, H = 1000, 196
b = frame(W, H, GD)
_, s = chip(26, 20, "PRODUCTION · ARYA OMNITALK", GD, 10, 22, mono=True)
b += s
b += f'<text x="26" y="80" font-family="{SANS}" font-size="24" font-weight="800" fill="{TX}">Vehicle Re-Identification &amp; Forensic Search</text>'
b += text_block(26, 110, wrap_text("OSNet + ResNet embeddings with FAISS IVF to find the same vehicle across cameras for investigations.", 540, 14), 14, 22, SOFT)
b += chips_row(26, 152, ["OSNet", "ResNet", "FAISS IVF", "PyTorch", "FastAPI"], GD, 580)
for i, (big, lab) in enumerate([("150K+", "queries / day"), ("<100 ms", "per search"), ("30x", "faster retrieval")]):
    b += stat_box(610 + i * 126, 60, 116, 76, big, lab, GD)
save("p-reid.svg", wrap(W, H, b, "Vehicle re-identification and forensic search: 150K+ queries a day under 100 ms"))

# ---------- personal project cards ----------
PERSONAL = [
    ("MHADA Pune Explorer", "PRODUCT", "English/Marathi guide to the MHADA housing lottery: scheme finder, search over 2.68 lakh applications, EMI calculator.",
     "141K clicks · 1.56M impressions", ["Cloudflare Workers", "SEO"], GR),
    ("Data Annotation Studio", "OPEN SOURCE", "Offline labelling tool with YOLO auto-labelling, dataset health checks and YOLO/COCO export.",
     "100K images in 30 min on Orin NX", ["YOLO", "Python", "Jetson"], CY),
    ("DocuAI Studio", "GENAI · RAG", "Local RAG with hybrid FAISS + BM25 retrieval, cross-encoder reranking, OCR, knowledge graph and cited answers.",
     "48 API endpoints · Mistral via Ollama", ["FAISS", "BM25", "FastAPI"], GD),
    ("OmniSight", "AGENTS", "Event-driven multi-modal incident platform joining IoT, camera and audio signals with an investigating agent.",
     "Qdrant vector memory", ["Agents", "Qdrant", "FastAPI"], PU),
    ("CivicMind", "GENAI · AGENTS", "Decision support for city teams: Gemini agents, forecasting and a RAG assistant on Google Cloud.",
     "Multi-agent on Vertex AI", ["Gemini", "Vertex AI", "Next.js"], CY),
    ("JalTantra", "IOT + ML", "Smart irrigation with crop-disease detection, predictive analytics and a multilingual AI assistant.",
     "Rank 2 · SPPU Startup Olympiad 2025", ["IoT", "ML", "Python"], GR),
    ("KeyFlow AI", "DESKTOP APP", "Offline typing coach with 10 rule-based agents, shipped as a small Windows app.",
     "~18 MB · runs fully offline", ["Python", "Agents"], PK),
    ("Alumni Portal", "FULL STACK", "Django/DRF platform adopted by the college, with four role-based dashboards.",
     "19 models · 50+ REST APIs", ["Django", "DRF", "REST"], PU),
    ("E-Zero", "HACKATHON", "AI e-waste management system. Led the team to the national title.",
     "AIR 1 · Smart India Hackathon 2023", ["AI", "Python"], GD),
]
for n, (title, tag, desc, metric, tech, c) in enumerate(PERSONAL, 1):
    W, H = 330, 280
    b = frame(W, H, c)
    _, s = chip(20, 20, tag, c, 10, 22, mono=True)
    b += s
    b += f'<text x="{W-20}" y="36" text-anchor="end" font-family="{MONO}" font-size="11" fill="{MUTE}">P/{n:02d}</text>'
    b += f'<text x="20" y="80" font-family="{SANS}" font-size="19" font-weight="800" fill="{TX}">{escape(title)}</text>'
    dl = wrap_text(desc, 290, 13)
    assert len(dl) <= 4, title
    b += text_block(20, 108, dl, 13, 20, SOFT)
    b += f'<text x="20" y="200" font-family="{SANS}" font-size="13" font-weight="700" fill="{c}">{escape(metric)}</text>'
    b += f'<rect x="20" y="214" width="{W-40}" height="1" fill="{LINE}"/>'
    b += chips_row(20, 230, tech, c, W - 50)
    b += f'<text x="{W-22}" y="247" text-anchor="end" font-family="{SANS}" font-size="18" font-weight="700" fill="{c}">&#8599;</text>'
    save(f"c-{n:02d}.svg", wrap(W, H, b, f"{title}: {desc}"))

# ---------- awards ----------
AWARDS = [("AIR 1", "Smart India Hackathon 2023", "National Champion · team lead", "2023", "#ffd166", "1"),
          ("RANK 2", "SPPU Startup Olympiad 2025", "University level · JalTantra", "2025", "#cfd8e3", "2"),
          ("RUNNER-UP", "TIAA Global AI Hackathon", "Global · AI investment risk scoring", "GLOBAL", "#e0a06b", "3")]
body = ""
for i, (rank, ev, note, yr, c, medal) in enumerate(AWARDS):
    x = i * 342
    body += f'<g transform="translate({x} 0)">' + frame(316, 210, c)
    body += (f'<circle cx="54" cy="64" r="28" fill="{c}" opacity=".15"/><circle cx="54" cy="64" r="22" fill="none" stroke="{c}" stroke-width="3"/>'
             f'<text x="54" y="72" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="800" fill="{c}">{medal}</text>')
    _, s = chip(316 - 20 - (len(yr) * 10 * 0.62 + 20), 30, yr, c, 10, 22, mono=True)
    body += s
    body += f'<text x="24" y="134" font-family="{SANS}" font-size="30" font-weight="800" fill="{c}">{rank}</text>'
    body += f'<text x="24" y="162" font-family="{SANS}" font-size="15" font-weight="700" fill="{TX}">{escape(ev)}</text>'
    body += f'<text x="24" y="186" font-family="{SANS}" font-size="12.5" fill="{MUTE}">{escape(note)}</text></g>'
save("awards.svg", wrap(1000, 210, body, "Awards: AIR 1 Smart India Hackathon 2023; Rank 2 SPPU Startup Olympiad 2025; Global Runner-Up TIAA Global AI Hackathon"))

# ---------- education + certifications ----------
CERTS = [("GOOGLE", "Deploy Multi-Agent Architectures", "2026", CY), ("GOOGLE", "Engineer AI Agents with ADK", "2026", CY),
         ("GOOGLE CLOUD", "Gen AI Academy APAC, Cohort 2", "2026", CY), ("GOOGLE CLOUD", "Build AI Agents with Enterprise Databases", "2026", CY),
         ("MICROSOFT", "Introduction to Machine Learning Concepts", "2026", PU), ("NVIDIA DLI", "Getting Started with AI on Jetson Nano", "2025", GR)]
body = f'<g>{frame(370, 260, PU)}'
body += f'<text x="26" y="44" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{PU}">EDUCATION</text>'
body += text_block(26, 82, ["B.E. Electronics &", "Telecommunication"], 21, 28, TX, 800)
body += text_block(26, 152, ["Savitribai Phule Pune University", "Dr. VVP College of Engineering"], 13.5, 21, SOFT)
_, s = chip(26, 204, "2021 - 2025", PU, 10, 24, mono=True)
body += s
_, s = chip(146, 204, "FIRST CLASS", PU, 10, 24, mono=True, filled=True)
body += s + "</g>"
body += f'<g transform="translate(392 0)">{frame(608, 260, CY)}'
body += f'<text x="26" y="44" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{CY}">CERTIFICATIONS</text>'
for i, (iss, name, yr, c) in enumerate(CERTS):
    yy = 64 + i * 31
    body += f'<rect x="26" y="{yy}" width="114" height="22" rx="11" fill="{BG}" stroke="{c}" stroke-opacity=".6"/>'
    body += f'<text x="83" y="{yy + 15}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1" fill="{c}">{iss}</text>'
    body += f'<text x="154" y="{yy + 16}" font-family="{SANS}" font-size="13.5" fill="{TX}">{escape(name)}</text>'
    body += f'<text x="582" y="{yy + 16}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTE}">{yr}</text>'
body += "</g>"
save("education.svg", wrap(1000, 260, body, "Education: B.E. Electronics and Telecommunication, SPPU, 2021-2025, First Class. Certifications from Google, Google Cloud, Microsoft and NVIDIA."))

# ---------- writing cards ----------
POSTS = [("w-1", "PERFORMANCE", "Twelve cameras, one GPU: the lock that ate 90% of our frame time", GR),
         ("w-2", "DEBUGGING", "The dog that never raised an alert: debugging a silent miss", CY),
         ("w-3", "GROWTH", "141K Google clicks in three months: building MHADA Pune Explorer", GD),
         ("w-4", "GENAI", "Building a production RAG pipeline", PU)]
for slug, tag, title, c in POSTS:
    W, H = 490, 150
    b = frame(W, H, c)
    _, s = chip(22, 20, tag, c, 10, 22, mono=True)
    b += s
    tl = wrap_text(title, 440, 17.5)
    assert len(tl) <= 2, title
    b += text_block(22, 78, tl, 17.5, 24, TX, 700)
    b += f'<text x="22" y="132" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{MUTE}">shubhamkulkarni.me/blog</text>'
    b += f'<text x="{W-26}" y="132" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2" fill="{c}">READ &#8594;</text>'
    save(f"{slug}.svg", wrap(W, H, b, title))

# ---------- contact cards ----------
CONTACT = [("k-email", "EMAIL", "kulkarnishub377@gmail.com", "#ea4335"),
           ("k-linkedin", "LINKEDIN", "in/shubhkulk21", "#4c9be8"),
           ("k-web", "PORTFOLIO", "shubhamkulkarni.me", CY),
           ("k-cv", "RESUME", "Download PDF", GR)]
for slug, k, v, c in CONTACT:
    W, H = 240, 110
    b = frame(W, H, c)
    b += f'<text x="20" y="42" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{c}">{k}</text>'
    size = 13 if len(v) > 20 else 16
    b += f'<text x="20" y="74" font-family="{SANS}" font-size="{size}" font-weight="700" fill="{TX}">{escape(v)}</text>'
    b += f'<text x="{W-20}" y="42" text-anchor="end" font-family="{SANS}" font-size="16" font-weight="700" fill="{c}">&#8599;</text>'
    save(f"{slug}.svg", wrap(W, H, b, f"{k}: {v}"))

print("built", len(list(OUT.glob("*.svg"))), "svgs")


# =====================================================================
#  Light theme: every graphic gets a light twin in assets/light/
#  (README switches with <picture> + prefers-color-scheme)
# =====================================================================
import re

LIGHT = OUT / "light"
LIGHT.mkdir(exist_ok=True)

GEN_MAP = {  # dark -> light, for generated cards
    "#070b1a": "#ffffff", "#0b1630": "#f6f8fa", "#1b3358": "#d0d7de", "#e6f1ff": "#1f2328",
    "#6f8db3": "#57606a", "#b8c7dc": "#424a53", "#00b4d8": "#0077b6", "#00ff9c": "#1a7f37",
    "#ffd166": "#9a6700", "#a78bfa": "#8250df", "#ff7aa2": "#bf3989", "#cfd8e3": "#6e7781",
    "#e0a06b": "#a0522d", "#4c9be8": "#0969da", "#ea4335": "#cf222e",
}


def recolor(svg, mapping):
    return re.sub("|".join(re.escape(k) for k in mapping), lambda m: mapping[m.group(0)], svg)


SKIP = {"terminal.svg", "hero.svg", "pipeline.svg"}
for f in OUT.glob("*.svg"):
    if f.name not in SKIP:
        (LIGHT / f.name).write_text(recolor(f.read_text(encoding="utf-8"), GEN_MAP), encoding="utf-8")

# pipeline: light nodes, keep the two highlighted (cyan) nodes white-on-cyan
p = (OUT / "pipeline.svg").read_text(encoding="utf-8")
p = p.replace('stop-color="#0d2b57"', 'stop-color="#ffffff"').replace('stop-color="#071a38"', 'stop-color="#eef3f8"')
p = p.replace('<rect width="1000" height="190" rx="14" fill="#050816"/>', '<rect width="1000" height="190" rx="14" fill="#f6f8fa"/>')
p = p.replace('stroke="#1b3358"', 'stroke="#d0d7de"').replace('stroke="#1b3d6b"', 'stroke="#d0d7de"')
p = p.replace('stroke="#2b5d9b"', 'stroke="#b6cbe0"').replace('fill="#7fb4e0"', 'fill="#57606a"')
p = re.sub(r'(fill="url\(#n\)"[^>]*/>\s*<text[^>]*?)fill="#ffffff"', r'\1fill="#1f2328"', p)
p = p.replace('fill="#0b3d2e" stroke="#00ff9c"', 'fill="#dafbe1" stroke="#1a7f37"')
p = re.sub(r'(fill="#dafbe1"[^>]*/>\s*<text[^>]*?)fill="#ffffff"', r'\1fill="#1f2328"', p)
p = p.replace('fill="#9dffd2"', 'fill="#1a7f37"').replace('fill="#48cae4">VIDS', 'fill="#0077b6">VIDS').replace('fill="#5b7a99"', 'fill="#57606a"')
(LIGHT / "pipeline.svg").write_text(p, encoding="utf-8")
from hero_build import hero
(OUT / "hero.svg").write_text(hero("dark"), encoding="utf-8")
(LIGHT / "hero.svg").write_text(hero("light"), encoding="utf-8")
print("light variants:", len(list(LIGHT.glob("*.svg"))))
