"""Peças comuns dos painéis NERV (cores, fontes, padrões, moldura)."""
AMB, DAM, RED, GRN, BLU, WHT = "#FF9A1F", "#6B3A0A", "#FF2A1A", "#3DFF5A", "#3BA0FF", "#F4EEE4"

STYLE = f"""
    <style>
      .mono{{font-family:'Cascadia Mono',Consolas,'DejaVu Sans Mono',monospace}}
      .jp{{font-family:'Yu Gothic','Hiragino Sans','Noto Sans CJK JP',sans-serif;font-weight:700}}
      .serif{{font-family:'Times New Roman',Times,'Liberation Serif',serif;font-weight:700}}
      .amb{{fill:{AMB}}} .dim{{fill:{DAM}}} .grn{{fill:{GRN}}} .red{{fill:{RED}}} .wht{{fill:{WHT}}}
    </style>"""

def defs(w, h, extra=""):
    return f"""
  <defs>
    <pattern id="hex" width="34.64" height="60" patternUnits="userSpaceOnUse">
      <g fill="none" stroke="{AMB}" stroke-width="1">
        <path d="M17.32 0 L34.64 10 L34.64 30 L17.32 40 L0 30 L0 10 Z"/>
        <path d="M0 40 L17.32 50 L17.32 70 L0 80 L-17.32 70 L-17.32 50 Z"/>
        <path d="M34.64 40 L51.96 50 L51.96 70 L34.64 80 L17.32 70 L17.32 50 Z"/>
      </g>
    </pattern>
    <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity=".4"/></pattern>
    <pattern id="hazard" width="24" height="10" patternUnits="userSpaceOnUse" patternTransform="skewX(-35)"><rect width="12" height="10" fill="{AMB}"/></pattern>
    <radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".85"/></radialGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMB}" stop-opacity="0"/><stop offset=".85" stop-color="{AMB}" stop-opacity=".06"/><stop offset="1" stop-color="#FFD9A0" stop-opacity=".14"/></linearGradient>
    <filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    {extra}
  </defs>{STYLE}"""

def open_svg(w, h, label, extra_defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            + defs(w, h, extra_defs)
            + f'\n  <rect width="{w}" height="{h}" fill="#000"/>\n  <rect width="{w}" height="{h}" fill="url(#hex)" opacity=".07"/>')

def title_bar(w, jp, en, code):
    """Barra de título no estilo dos monitores: kanji em bloco + título + código à direita."""
    return f"""
  <rect x="16" y="14" width="{len(jp)*16+16}" height="24" fill="{AMB}"/>
  <text x="24" y="32" class="jp" font-size="15" fill="#000">{jp}</text>
  <text x="{len(jp)*16+42}" y="31" class="mono amb" font-size="14" font-weight="700" letter-spacing="1">{en}</text>
  <text x="{w-18}" y="31" class="mono dim" font-size="10" text-anchor="end">{code}</text>
  <line x1="16" y1="46" x2="{w-16}" y2="46" stroke="{DAM}"/>"""

def close_svg(w, h, sweep_dur=5):
    return f"""
  <rect x="0" y="-60" width="{w}" height="60" fill="url(#sweep)"><animate attributeName="y" values="-60;{h}" dur="{sweep_dur}s" repeatCount="indefinite"/></rect>
  <rect width="{w}" height="{h}" fill="url(#scan)"/>
  <rect width="{w}" height="{h}" fill="url(#vig)"/>
  <path d="M1 14 L14 1 L{w-1} 1 L{w-1} {h-14} L{w-14} {h-1} L1 {h-1} Z" fill="none" stroke="{DAM}" stroke-width="1.5"/>
</svg>
"""

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
