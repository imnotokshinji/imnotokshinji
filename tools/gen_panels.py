"""Gera os painéis estáticos (animados) do perfil: pilot, radar, armament, footer."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nerv import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
def save(name, svg):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg); print(name, len(svg), "bytes")

# ── PILOT DATA ────────────────────────────────────────────────────
def pilot():
    W, H = 490, 300
    rows = [("PILOT", "IMNOTOKSHINJI", WHT), ("CLASS", "CYBERSECURITY ENTHUSIAST", AMB),
            ("ROLE", "PENTESTER // BUG HUNTER", AMB), ("MAIN ARM", "PYTHON", GRN),
            ("UNIT", "TERMINAL-01 // WSL", AMB), ("STATUS", "正常  ALL SYSTEMS NOMINAL", GRN)]
    s = open_svg(W, H, "Pilot data")
    s += title_bar(W, "操縦者", "PILOT DATA", "FILE:PILOT_01")
    # portrait frame: hex emblem with rotating ring
    s += f"""
  <g transform="translate(400,140)">
    <circle r="54" fill="none" stroke="{DAM}" stroke-width="1"/>
    <circle r="54" fill="none" stroke="{AMB}" stroke-width="2" stroke-dasharray="40 300">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/></circle>
    <circle r="44" fill="none" stroke="{DAM}" stroke-dasharray="2 4"/>
    <polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="{AMB}" fill-opacity=".08" stroke="{AMB}" stroke-width="1.5"/>
    <text y="8" class="serif wht" font-size="26" text-anchor="middle">01</text>
    <text y="76" class="mono dim" font-size="9" text-anchor="middle">IDENT. CONFIRMED</text>
  </g>"""
    # data rows with "reading" reveal
    for i, (k, v, col) in enumerate(rows):
        y = 78 + i * 30; t0 = 0.3 + i * 0.35
        s += f"""
  <text x="22" y="{y}" class="mono dim" font-size="11">{k}</text>
  <line x1="96" y1="{y-4}" x2="104" y2="{y-4}" stroke="{DAM}"/>
  <text x="112" y="{y}" class="{'jp' if '正常' in v else 'mono'}" font-size="13" fill="{col}" font-weight="700" opacity="0">{v}
    <animate attributeName="opacity" values="0;0;1;.3;1;1" keyTimes="0;{t0/10:.3f};{(t0+.08)/10:.3f};{(t0+.14)/10:.3f};{(t0+.2)/10:.3f};1" dur="10s" repeatCount="indefinite"/></text>"""
    # status bars (no fake percentages: just live activity bars)
    s += f'\n  <text x="22" y="268" class="mono dim" font-size="9">NEURAL LINK</text>'
    for i in range(24):
        x = 96 + i * 11; d = 0.8 + (i * 7 % 11) / 10
        s += f'\n  <rect x="{x}" y="258" width="8" height="12" fill="{GRN}"><animate attributeName="opacity" values=".15;1;.15" dur="{d:.1f}s" begin="{i*0.07:.2f}s" repeatCount="indefinite"/></rect>'
    s += close_svg(W, H)
    save("pilot.svg", s)

# ── ANGEL DETECTION RADAR ─────────────────────────────────────────
def radar():
    W, H = 490, 300
    cx, cy, R = 120, 172, 100
    extra = f"""<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GRN}" stop-opacity="0"/><stop offset="1" stop-color="{GRN}" stop-opacity=".55"/></linearGradient>"""
    s = open_svg(W, H, "Angel detection radar", extra)
    s += title_bar(W, "探知", "TARGET SCAN", "PATTERN:BLUE")
    s += f"""
  <g transform="translate({cx},{cy})">
    {''.join(f'<circle r="{r}" fill="none" stroke="{DAM}" stroke-width="1"/>' for r in (25, 50, 75, R))}
    <line x1="-{R}" y1="0" x2="{R}" y2="0" stroke="{DAM}"/><line x1="0" y1="-{R}" x2="0" y2="{R}" stroke="{DAM}"/>
    <g><path d="M0 0 L{R} 0 A{R} {R} 0 0 0 {R*math.cos(math.radians(-40)):.1f} {R*math.sin(math.radians(-40)):.1f} Z" fill="url(#beam)"/>
       <line x1="0" y1="0" x2="{R}" y2="0" stroke="{GRN}" stroke-width="1.5" filter="url(#glow)"/>
       <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/></g>"""
    blips = [(-40, 60, "01"), (115, 80, "02"), (200, 40, "03"), (300, 70, "04")]
    for ang, dist, lab in blips:
        a = math.radians(ang); x, y = dist * math.cos(a), dist * math.sin(a)
        begin = ((ang % 360) / 360) * 4
        s += f"""
    <g transform="translate({x:.1f},{y:.1f})" opacity="0">
      <polygon points="0,-6 5,-3 5,3 0,6 -5,3 -5,-3" fill="{RED}" filter="url(#glow)"/>
      <text x="9" y="4" class="mono red" font-size="9">{lab}</text>
      <animate attributeName="opacity" values="1;.2;0" dur="4s" begin="{begin:.2f}s" repeatCount="indefinite"/></g>"""
    s += "\n  </g>"
    ops = [("01", "PENTEST", "承認"), ("02", "BUG HUNTING", "承認"), ("03", "PYTHON AUTOMATION", "承認"), ("04", "RESPONSIBLE DISCLOSURE", "承認")]
    for i, (n, name, v) in enumerate(ops):
        y = 86 + i * 40
        s += f"""
  <rect x="246" y="{y-17}" width="226" height="30" fill="{AMB}" fill-opacity=".05" stroke="{DAM}"/>
  <text x="254" y="{y+3}" class="mono red" font-size="11" font-weight="700">{n}</text>
  <text x="276" y="{y+3}" class="mono amb" font-size="11" font-weight="700">{name}</text>
  <text x="464" y="{y+5}" class="jp grn" font-size="14" text-anchor="end" filter="url(#glow)">{v}</text>"""
    s += f"""
  <text x="246" y="262" class="mono dim" font-size="9">BLOOD TYPE: BLUE // TARGETS ACQUIRED: 04</text>
  <text x="246" y="276" class="mono amb" font-size="9">FOUND A VULN? REPORT IT RESPONSIBLY.</text>"""
    s += close_svg(W, H, 6)
    save("radar.svg", s)

# ── ARMAMENT (stack) ──────────────────────────────────────────────
def armament():
    items = [("PYTHON", "PY"), ("BASH", "SH"), ("POWERSHELL", "PS"), ("LINUX", "LX"), ("WSL", "WS"), ("WINDOWS", "WN"), ("GIT", "GT")]
    W, H = 1000, 190
    s = open_svg(W, H, "Armament")
    s += title_bar(W, "装備", "ARMAMENT // STACK", f"LOADOUT:{len(items):02d}")
    n = len(items); step = (W - 120) / (n - 1)
    for i, (name, ab) in enumerate(items):
        x = 60 + i * step; y = 112; r = 38
        pts = " ".join(f"{x + r*math.cos(math.radians(60*k-30)):.1f},{y + r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
        t = i * 0.45
        s += f"""
  <polygon points="{pts}" fill="{AMB}" fill-opacity=".06" stroke="{AMB}" stroke-width="1.8">
    <animate attributeName="fill-opacity" values=".06;.35;.06;.06" keyTimes="0;.06;.2;1" dur="{n*0.45+1:.2f}s" begin="{t:.2f}s" repeatCount="indefinite"/></polygon>
  <text x="{x:.1f}" y="{y+9}" class="serif wht" font-size="26" text-anchor="middle">{ab}</text>
  <text x="{x:.1f}" y="{y+58}" class="mono amb" font-size="11" font-weight="700" text-anchor="middle">{name}</text>
  <text x="{x:.1f}" y="{y-44}" class="mono dim" font-size="8" text-anchor="middle">ARM-{i+1:02d}</text>"""
    s += close_svg(W, H, 4)
    save("armament.svg", s)

# ── FOOTER ────────────────────────────────────────────────────────
def footer():
    W, H = 1000, 110
    s = open_svg(W, H, "End of transmission")
    s += f"""
  <svg x="0" y="12" width="{W}" height="10"><rect x="-48" width="{W+96}" height="10" fill="url(#hazard)"><animateTransform attributeName="transform" type="translate" from="0 0" to="24 0" dur="2s" repeatCount="indefinite"/></rect></svg>
  <svg x="0" y="{H-22}" width="{W}" height="10"><rect x="-48" width="{W+96}" height="10" fill="url(#hazard)"><animateTransform attributeName="transform" type="translate" from="24 0" to="0 0" dur="2s" repeatCount="indefinite"/></rect></svg>
  <g transform="translate(40,70) scale(.62,1)"><text class="serif wht" font-size="38">END OF TRANSMISSION</text></g>
  <text x="430" y="62" class="mono amb" font-size="12">GOD'S IN HIS HEAVEN.</text>
  <text x="430" y="78" class="mono amb" font-size="12">ALL'S RIGHT WITH THE WORLD.</text>
  <text x="{W-40}" y="70" class="jp red" font-size="22" text-anchor="end" filter="url(#glow)">通信終了<animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite" calcMode="discrete"/></text>"""
    s += close_svg(W, H, 3)
    save("footer.svg", s)

if __name__ == "__main__":
    pilot(); radar(); armament(); footer()
