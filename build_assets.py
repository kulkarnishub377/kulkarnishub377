"""Builds every graphic in the profile README, in a dark and a light version.

    python build_assets.py   ->  assets/*.svg (dark)  and  assets/light/*.svg (light)

Design: flat, neutral GitHub greys, one blue accent, no gradients.
Edit the data lists below, re-run, commit.
"""
import shutil
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).parent / "assets"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'Consolas','Courier New',monospace"

THEMES = {
    "dark": dict(page="#0d1117", card="#161b22", line="#30363d", tx="#e6edf3", soft="#c9d1d9",
                 mute="#8b949e", acc="#58a6ff", ok="#3fb950", okbg="#0f2a18",
                 gold="#d29922", silver="#8b949e", bronze="#db6d28"),
    "light": dict(page="#f6f8fa", card="#ffffff", line="#d0d7de", tx="#1f2328", soft="#424a53",
                  mute="#656d76", acc="#0969da", ok="#1a7f37", okbg="#dafbe1",
                  gold="#9a6700", silver="#6e7781", bronze="#bc4c00"),
}

# ----------------------------------------------------------------- content
GLANCE = [("ROLE", "Software Engineer, AI/ML"), ("COMPANY", "Arya Omnitalk (Arvind Group)"),
          ("FOCUS", "Computer vision · Edge AI · GenAI"), ("STACK", "YOLO · TensorRT · Jetson · FastAPI"),
          ("LOCATION", "Pune, India")]
HERO_STATS = [("50K+", "vehicles read a day"), ("12 : 1", "cameras per GPU"),
              ("126 ms", "detect + track"), ("AIR 1", "Smart India Hackathon")]

WORK = [
    ("p-vids", "VIDS", "Edge AI highway enforcement",
     "Records every passing vehicle plus 16 violation and incident types: helmet, triple riding, seatbelt, speed, wrong-way and lane rules.",
     [("50K+", "vehicles / day"), ("90%+", "ANPR accuracy"), ("7", "models / node")],
     ["TensorRT", "YOLO", "ByteTrack", "PaddleOCR", "FastAPI"]),
    ("p-tmcs", "TMCS", "Highway incident detection",
     "Turns existing PTZ cameras into automatic incident detectors aligned with NHAI ATMS standards, with night-glare filtering and PTZ-aware zones.",
     [("26", "streams / GPU"), ("7", "incident rules"), ("SHA-256", "evidence")],
     ["YOLO", "RT-DETR", "Tracking", "PostgreSQL", "Docker"]),
]
SIDE = [
    ("c-01", "MHADA Pune Explorer", "PRODUCT",
     "English/Marathi guide to the MHADA housing lottery: scheme finder, search over 2.68 lakh applications, EMI calculator.",
     "141K Google clicks in 3 months", ["Cloudflare Workers", "SEO"]),
    ("c-02", "Data Annotation Studio", "OPEN SOURCE",
     "Offline labelling tool with YOLO auto-labelling, dataset health checks and YOLO/COCO export.",
     "100K images in 30 min on Orin NX", ["YOLO", "Python", "Jetson"]),
    ("c-03", "DocuAI Studio", "GENAI · RAG",
     "Local RAG with hybrid FAISS + BM25 retrieval, cross-encoder reranking, OCR and cited answers.",
     "48 API endpoints · Mistral via Ollama", ["FAISS", "BM25", "FastAPI"]),
]
STACK = [
    ("VISION + EDGE", ["YOLO", "RT-DETR", "ByteTrack", "PaddleOCR", "OpenCV", "TensorRT", "CUDA", "Jetson"]),
    ("GENAI", ["RAG", "LangGraph", "LangChain", "FAISS", "Qdrant", "Gemini", "Ollama"]),
    ("BACKEND + OPS", ["Python", "FastAPI", "PostgreSQL", "Redis", "Docker", "Linux", "GCP"]),
]
AWARDS = [("AIR 1", "Smart India Hackathon 2023", "National Champion · team lead", "2023", "gold", "1"),
          ("RANK 2", "SPPU Startup Olympiad 2025", "University level · JalTantra", "2025", "silver", "2"),
          ("RUNNER-UP", "TIAA Global AI Hackathon", "Global · AI investment risk scoring", "GLOBAL", "bronze", "3")]
CONTACT = [("k-email", "EMAIL", "kulkarnishub377@gmail.com"), ("k-linkedin", "LINKEDIN", "in/shubhkulk21"),
           ("k-web", "PORTFOLIO", "shubhamkulkarni.me"), ("k-cv", "RESUME", "Download PDF")]


# ----------------------------------------------------------------- helpers
def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}">{body}</svg>')


def text(x, y, s, size, fill, weight=400, family=SANS, anchor="start", spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(s)}</text>')


def wrap_text(s, max_w, size, factor=0.55):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if len(t) * size * factor > max_w and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + ([cur] if cur else [])


def card(w, h, T, fill=None):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{fill or T["card"]}" '
            f'stroke="{T["line"]}"/>')


def chips(x, y, items, T, limit, size=11.5, h=24):
    out = ""
    for it in items:
        w = len(it) * size * 0.58 + 22
        assert x + w <= limit, f"chip overflow: {it}"
        out += (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" fill="{T["page"]}" stroke="{T["line"]}"/>'
                + text(f"{x + w/2:.0f}", f"{y + h/2 + size*0.36:.1f}", it, size, T["soft"], 600, anchor="middle"))
        x += w + 6
    return out


def arrow(x, y, T):
    return text(x, y, "↗", 18, T["acc"], 700, anchor="end")


# ----------------------------------------------------------------- components
def hero(T):
    W, H = 1000, 340
    b = card(W, H, T)
    b += text(48, 72, "SOFTWARE ENGINEER · AI/ML", 13, T["acc"], 700, MONO, spacing=2)
    b += text(46, 132, "Shubham Kulkarni", 54, T["tx"], 800)
    b += text(48, 170, "Real-time computer vision on edge hardware.", 18, T["mute"])
    for i, (v, l) in enumerate(HERO_STATS):
        x, y = 48 + (i % 2) * 256, 206 + (i // 2) * 56
        b += (f'<rect x="{x}" y="{y}" width="248" height="46" rx="8" fill="{T["page"]}" stroke="{T["line"]}"/>'
              + text(x + 16, y + 30, v, 20, T["acc"], 800) + text(x + 234, y + 29, l, 13, T["mute"], anchor="end"))
    CX, CY, CW, CH = 596, 32, 372, 276
    b += f'<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="12" fill="{T["page"]}" stroke="{T["line"]}"/>'
    b += text(CX + 22, CY + 40, "AT A GLANCE", 12, T["mute"], 700, MONO, spacing=2)
    px = CX + CW - 22 - 136
    b += (f'<rect x="{px}" y="{CY + 22}" width="136" height="26" rx="13" fill="{T["okbg"]}" stroke="{T["ok"]}" stroke-opacity=".5"/>'
          f'<circle cx="{px + 16}" cy="{CY + 35}" r="4.5" fill="{T["ok"]}"><animate attributeName="opacity" values="1;.3;1" dur="1.8s" repeatCount="indefinite"/></circle>'
          + text(px + 28, CY + 39.5, "OPEN TO ROLES", 11, T["ok"], 700, MONO, spacing=1))
    for i, (k, v) in enumerate(GLANCE):
        y = CY + 78 + i * 42
        b += text(CX + 22, y, k, 10.5, T["mute"], 400, MONO, spacing=2)
        b += text(CX + 22, y + 19, v, 15, T["tx"], 600)
        if i < len(GLANCE) - 1:
            b += f'<rect x="{CX + 22}" y="{y + 29}" width="{CW - 44}" height="1" fill="{T["line"]}"/>'
    return svg(W, H, b, "Shubham Kulkarni, Software Engineer AI/ML at Arya Omnitalk. Real-time computer vision on edge hardware. Open to roles.")


def work_card(T, title, sub, desc, stats, tech):
    W, H = 490, 300
    b = card(W, H, T)
    b += text(24, 40, "PRODUCTION · ARYA OMNITALK", 11, T["mute"], 700, MONO, spacing=1.5) + arrow(W - 22, 44, T)
    b += text(24, 86, title, 30, T["tx"], 800) + text(24, 112, sub, 15, T["acc"], 600)
    lines = wrap_text(desc, 440, 13.5)
    assert len(lines) <= 3, title
    b += "".join(text(24, 142 + i * 20, l, 13.5, T["soft"]) for i, l in enumerate(lines))
    for i, (big, lab) in enumerate(stats):
        x = 24 + i * 150
        b += (f'<rect x="{x}" y="200" width="140" height="52" rx="8" fill="{T["page"]}" stroke="{T["line"]}"/>'
              + text(x + 12, 224, big, 19, T["acc"], 800) + text(x + 12, 242, lab, 11, T["mute"]))
    b += chips(24, 266, tech, T, W - 20, 11, 22)
    return svg(W, H, b, f"{title}: {sub}. {desc}")


def side_card(T, title, tag, desc, metric, tech):
    W, H = 330, 250
    b = card(W, H, T)
    b += text(20, 36, tag, 10.5, T["mute"], 700, MONO, spacing=1.5) + arrow(W - 20, 40, T)
    b += text(20, 72, title, 18, T["tx"], 800)
    lines = wrap_text(desc, 290, 13)
    assert len(lines) <= 4, title
    b += "".join(text(20, 98 + i * 19, l, 13, T["soft"]) for i, l in enumerate(lines))
    b += text(20, 186, metric, 13, T["acc"], 700)
    b += chips(20, 206, tech, T, W - 16, 11, 22)
    return svg(W, H, b, f"{title}: {desc}")


def stack(T):
    W, H = 1000, 160
    b = card(W, H, T)
    for i, (lab, items) in enumerate(STACK):
        y = 24 + i * 42
        b += text(28, y + 17, lab, 11, T["mute"], 700, MONO, spacing=2)
        b += chips(200, y, items, T, W - 20, 12, 26)
    return svg(W, H, b, "Toolbox: " + "; ".join(f"{l}: {', '.join(i)}" for l, i in STACK))


def awards(T):
    W, H = 1000, 180
    b = ""
    for i, (rank, ev, note, yr, medal, n) in enumerate(AWARDS):
        x = i * 342
        c = T[medal]
        b += f'<g transform="translate({x} 0)">{card(316, H, T)}'
        b += (f'<circle cx="46" cy="50" r="20" fill="none" stroke="{c}" stroke-width="2.5"/>'
              + text(46, 57, n, 18, c, 800, anchor="middle") + text(292, 44, yr, 11, T["mute"], 700, MONO, "end", 1.5))
        b += text(24, 116, rank, 26, T["tx"], 800) + text(24, 142, ev, 14, T["soft"], 600) + text(24, 162, note, 12, T["mute"])
        b += "</g>"
    return svg(W, H, b, "Awards: " + "; ".join(f"{a[0]} {a[1]}" for a in AWARDS))


def contact(T, label, value):
    W, H = 240, 96
    b = card(W, H, T) + text(20, 38, label, 11, T["mute"], 700, MONO, spacing=2) + arrow(W - 18, 40, T)
    b += text(20, 68, value, 13 if len(value) > 20 else 16, T["tx"], 700)
    return svg(W, H, b, f"{label}: {value}")


# ----------------------------------------------------------------- build
if ROOT.exists():
    shutil.rmtree(ROOT)
for name, T in THEMES.items():
    out = ROOT if name == "dark" else ROOT / "light"
    out.mkdir(parents=True, exist_ok=True)
    files = {"hero.svg": hero(T), "stack.svg": stack(T), "awards.svg": awards(T)}
    for slug, *rest in WORK:
        files[f"{slug}.svg"] = work_card(T, *rest)
    for slug, *rest in SIDE:
        files[f"{slug}.svg"] = side_card(T, *rest)
    for slug, *rest in CONTACT:
        files[f"{slug}.svg"] = contact(T, *rest)
    for fn, s in files.items():
        (out / fn).write_text(s, encoding="utf-8")
print("built", len(list(ROOT.rglob("*.svg"))), "svgs")
