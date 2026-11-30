"""Hero banner, built natively for dark and light themes. Imported by build_assets.py."""
from xml.sax.saxutils import escape

SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'Consolas','Courier New',monospace"


def _car(col):
    return (f'<rect x="-55" y="-30" width="110" height="44" rx="10" fill="{col}"/>'
            '<path d="M-38 -30L-28 -56H28L38 -30Z" fill="#0b1630" opacity=".9"/>'
            '<circle cx="-40" cy="-12" r="7" fill="#ffe66d"/><circle cx="40" cy="-12" r="7" fill="#ffe66d"/>'
            '<rect x="-20" y="-2" width="40" height="11" rx="2" fill="#f5f5f5"/>'
            '<rect x="-50" y="12" width="16" height="12" rx="3" fill="#05070f"/>'
            '<rect x="34" y="12" width="16" height="12" rx="3" fill="#05070f"/>')


def _mover(col, lab, bc, end_x, begin):
    spl = 'calcMode="spline" keyTimes="0;1" keySplines=".55 0 .9 .6"'
    return (f'<g transform="translate(775 156)"><animateTransform attributeName="transform" type="translate" values="775 156;{end_x} 432" '
            f'{spl} dur="4.4s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<g transform="scale(.1)"><animateTransform attributeName="transform" type="scale" values=".1;1.35" {spl} dur="4.4s" '
            f'begin="{begin}s" repeatCount="indefinite"/>{_car(col)}'
            f'<rect x="-62" y="-64" width="124" height="92" fill="none" stroke="{bc}" stroke-width="2" stroke-dasharray="6 4"/>'
            f'<rect x="-62" y="-80" width="96" height="16" fill="{bc}"/>'
            f'<text x="-57" y="-68" font-family="{MONO}" font-size="11" font-weight="700" fill="#03121a">{lab}</text></g></g>')


def hero(theme):
    dark = theme == "dark"
    P = dict(bg1="#050816" if dark else "#f7fbff", bg2="#0a1f44" if dark else "#d9ebf7",
             grid="#1b3358" if dark else "#c3d9ea", tx="#ffffff" if dark else "#0b1630",
             mute="#8aa4c8" if dark else "#57606a", cell="#0b1630" if dark else "#ffffff",
             cellb="#1b3358" if dark else "#c9d6e2", a1="#48cae4" if dark else "#0077b6",
             a2="#00ff9c" if dark else "#0a9b6b", gold="#ffd166" if dark else "#9a6700")

    # plate readout: three plates, each visible for a third of the loop
    plates = ["MH 12 AB 4821", "MH 14 KT 0937", "MH 09 CX 7765"]
    pl = ""
    for i, txt in enumerate(plates):
        s, e = i / 3, (i + 1) / 3
        kt = f"0;{max(s, 0.001):.3f};{e - 0.005:.3f};{e:.3f};1" if i < 2 else f"0;{s:.3f};{s + 0.005:.3f};0.999;1"
        vals = "1;1;1;0;0" if i == 0 else ("0;0;1;1;0" if i == 2 else "0;0;1;0;0")
        if i == 1:
            kt = f"0;{s:.3f};{s + 0.005:.3f};{e:.3f};1"
            vals = "0;0;1;0;0"
        if i == 0:
            kt = f"0;0.001;{e - 0.005:.3f};{e:.3f};1"
        pl += (f'<text x="680" y="374" font-family="{MONO}" font-size="15" font-weight="700" fill="#00ff9c" '
               f'opacity="{1 if i == 0 else 0}">{txt}<animate attributeName="opacity" values="{vals}" '
               f'keyTimes="{kt}" dur="6.6s" calcMode="discrete" repeatCount="indefinite"/></text>')

    specs = [("50K+", "vehicles read a day"), ("12 : 1", "cameras per GPU"),
             ("126 ms", "detect + track"), ("AIR 1", "Smart India Hackathon")]
    cells = ""
    for i, (v, l) in enumerate(specs):
        x, y = 48 + (i % 2) * 254, 284 + (i // 2) * 56
        col = P["gold"] if v == "AIR 1" else (P["a2"] if i == 0 else P["a1"])
        cells += (f'<g transform="translate({x} {y})"><rect width="242" height="46" rx="8" fill="{P["cell"]}" stroke="{P["cellb"]}"/>'
                  f'<rect width="4" height="46" rx="2" fill="{col}"/>'
                  f'<text x="16" y="30" font-family="{SANS}" font-size="20" font-weight="800" fill="{col}">{escape(v)}</text>'
                  f'<text x="228" y="29" text-anchor="end" font-family="{SANS}" font-size="13" fill="{P["mute"]}">{escape(l)}</text></g>')

    VX, VY, VW, VH = 588, 32, 376, 356
    B = VY + VH
    body = f'''<defs>
<linearGradient id="hb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P["bg1"]}"/><stop offset="1" stop-color="{P["bg2"]}"/></linearGradient>
<linearGradient id="hn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P["a1"]}"/><stop offset="1" stop-color="{P["a2"]}"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a36"/><stop offset="1" stop-color="#1d4e6e"/></linearGradient>
<linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2233"/><stop offset="1" stop-color="#0c111c"/></linearGradient>
<pattern id="hg" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{P["grid"]}" stroke-width=".6"/></pattern>
<clipPath id="vf"><rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="14"/></clipPath>
</defs>
<rect width="1000" height="420" fill="url(#hb)"/>
<rect width="1000" height="420" fill="url(#hg)" opacity=".7"/>
<text x="48" y="72" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{P["a1"]}">// AI/ML ENGINEER · PUNE, INDIA</text>
<text x="44" y="144" font-family="{SANS}" font-size="68" font-weight="800" fill="{P["tx"]}">Shubham</text>
<text x="44" y="214" font-family="{SANS}" font-size="68" font-weight="800" fill="url(#hn)">Kulkarni</text>
<text x="48" y="252" font-family="{SANS}" font-size="17" fill="{P["mute"]}">Computer vision and edge AI that run on real roads, in real time.</text>
{cells}
<g clip-path="url(#vf)">
  <rect x="{VX}" y="{VY}" width="{VW}" height="124" fill="url(#sky)"/>
  <rect x="{VX}" y="156" width="{VW}" height="232" fill="url(#gnd)"/>
  <path d="M765 156H785L960 {B}H590Z" fill="#2a3142"/>
  <path d="M765 156L590 {B}M785 156L960 {B}" stroke="#ffd166" stroke-width="2" opacity=".7"/>
  <path d="M775 156V{B}" stroke="#e9f1ff" stroke-width="3" stroke-dasharray="14 18" opacity=".7"><animate attributeName="stroke-dashoffset" from="0" to="-64" dur=".8s" repeatCount="indefinite"/></path>
  {_mover("#2ec4b6", "car 0.96 #12", "#00ff9c", 690, 0)}
  {_mover("#a78bfa", "car 0.94 #14", "#00ff9c", 862, -2.2)}
  <rect x="{VX}" y="{VY}" width="{VW}" height="2" fill="#00ff9c" opacity=".6"><animate attributeName="y" values="{VY};{B};{VY}" dur="5s" repeatCount="indefinite"/></rect>
  <rect x="{VX}" y="{VY}" width="{VW}" height="30" fill="#050816" opacity=".72"/>
  <circle cx="{VX + 18}" cy="{VY + 15}" r="5" fill="#ff4d6d"><animate attributeName="opacity" values="1;.15;1" dur="1.4s" repeatCount="indefinite"/></circle>
  <text x="{VX + 30}" y="{VY + 20}" font-family="{MONO}" font-size="11.5" fill="#cfe8ff">REC · CAM-07 · HIGHWAY</text>
  <text x="{VX + VW - 14}" y="{VY + 20}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="#00ff9c">25 FPS · TRT FP16</text>
  <rect x="{VX}" y="{B - 34}" width="{VW}" height="34" fill="#050816" opacity=".82"/>
  <text x="{VX + 14}" y="374" font-family="{MONO}" font-size="11.5" fill="#8aa4c8">ANPR ▸</text>
  {pl}
  <text x="{VX + VW - 14}" y="374" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="#cfe8ff">126 ms</text>
</g>
<rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="14" fill="none" stroke="{P["a1"]}" stroke-opacity=".7" stroke-width="1.5"/>
<path d="M{VX - 8} {VY + 22}V{VY - 8}H{VX + 22}M{VX + VW + 8} {VY + 22}V{VY - 8}H{VX + VW - 22}M{VX - 8} {B - 22}V{B + 8}H{VX + 22}M{VX + VW + 8} {B - 22}V{B + 8}H{VX + VW - 22}" fill="none" stroke="{P["a2"]}" stroke-width="2.5"/>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="1000" height="420" role="img" '
            f'aria-label="Shubham Kulkarni, AI/ML Engineer. Live camera view with vehicle detection and ANPR.">{body}</svg>')
