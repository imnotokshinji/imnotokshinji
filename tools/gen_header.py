import math
W,H=1000,300
# sync wave: periodic over 470px so the scroll loops seamlessly
def wave(x):
    return (math.sin(2*math.pi*x/470*3)*11 + math.sin(2*math.pi*x/470*11)*4 + math.sin(2*math.pi*x/470*23)*2)
pts=" ".join(f"{x},{218+wave(x):.1f}" for x in range(0,941,5))

T=12  # loop seconds
def kt(*ts): return ";".join(f"{t/T:.4f}" for t in ts)

def vote(cx, y, decide, ok=True):
    """deliberating text until `decide`, then result."""
    res = "承認" if ok else "否決"; cls = "ok" if ok else "ng"
    return f'''
      <text x="{cx}" y="{y}" class="jp wait">審議中<animate attributeName="opacity" values="1;.35;1;.35;1;0;0" keyTimes="{kt(0,decide*.25,decide*.5,decide*.75,decide-.01,decide,T)}" dur="{T}s" repeatCount="indefinite"/></text>
      <text x="{cx+3}" y="{y+2}" class="jp {cls}" opacity="0" filter="url(#glow)">{res}<animate attributeName="opacity" values="0;0;1;1" keyTimes="{kt(0,decide-.01,decide,T)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/></text>'''

def box(pts, cx, y0, name, area, decide, ok=True):
    col = "#3DFF5A" if ok else "#FF2A1A"
    return f'''
    <g>
      <polygon class="box" points="{pts}">
        <animate attributeName="fill-opacity" values=".04;.22;.04;.22;.04;.12;.12" keyTimes="{kt(0,decide*.25,decide*.5,decide*.75,decide-.01,decide,T)}" dur="{T}s" repeatCount="indefinite"/>
        <animate attributeName="fill" values="#FF9A1F;#FF9A1F;{col};{col}" keyTimes="{kt(0,decide-.01,decide,T)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
        <animate attributeName="stroke" values="#FF9A1F;#FF9A1F;{'#FF9A1F' if ok else '#FF2A1A'};{'#FF9A1F' if ok else '#FF2A1A'}" keyTimes="{kt(0,decide-.01,decide,T)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
      </polygon>
      <text x="{cx}" y="{y0+22}" class="name">{name}</text>
      <text x="{cx}" y="{y0+36}" class="dim" font-size="9" text-anchor="middle">{area}</text>{vote(cx, y0+61, decide, ok)}
    </g>'''

sync_vals=["41.3","43.8","39.6","42.1"]
sync_txt="".join(
  f'<text x="120" y="184" class="mono" font-size="10" fill="#FF9A1F" opacity="{1 if i==0 else 0}">{v}%<animate attributeName="opacity" values="{";".join("1" if j==i else "0" for j in range(4))};{"1" if i==0 else "0"}" keyTimes="0;.25;.5;.75;1" dur="{T/2}s" repeatCount="indefinite" calcMode="discrete"/></text>'
  for i,v in enumerate(sync_vals))

EMG0,EMG1 = 8.6, 10.4   # angel alert window
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="NERV MAGI SYSTEM — imnotokshinji">
  <defs>
    <pattern id="hex" width="34.64" height="60" patternUnits="userSpaceOnUse">
      <g fill="none" stroke="#FF9A1F" stroke-width="1">
        <path d="M17.32 0 L34.64 10 L34.64 30 L17.32 40 L0 30 L0 10 Z"/>
        <path d="M0 40 L17.32 50 L17.32 70 L0 80 L-17.32 70 L-17.32 50 Z"/>
        <path d="M34.64 40 L51.96 50 L51.96 70 L34.64 80 L17.32 70 L17.32 50 Z"/>
      </g>
    </pattern>
    <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity=".4"/></pattern>
    <pattern id="hazard" width="24" height="10" patternUnits="userSpaceOnUse" patternTransform="skewX(-35)"><rect width="12" height="10" fill="#FF9A1F"/></pattern>
    <pattern id="hazardR" width="24" height="10" patternUnits="userSpaceOnUse" patternTransform="skewX(-35)"><rect width="12" height="10" fill="#000"/></pattern>
    <radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".85"/></radialGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF9A1F" stop-opacity="0"/><stop offset=".85" stop-color="#FF9A1F" stop-opacity=".07"/><stop offset="1" stop-color="#FFD9A0" stop-opacity=".16"/></linearGradient>
    <filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
    <mask id="ripple">
      <circle cx="800" cy="140" r="0" fill="none" stroke="#fff" stroke-width="46" filter="url(#soft)">
        <animate attributeName="r" values="0;900" dur="4s" repeatCount="indefinite"/>
        <animate attributeName="stroke-opacity" values="1;0" dur="4s" repeatCount="indefinite"/>
      </circle>
    </mask>
    <clipPath id="type"><rect x="44" y="150" width="0" height="24"><animate attributeName="width" values="0;0;475;475" keyTimes="{kt(0,.4,2.2,T)}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>
    <clipPath id="graph"><rect x="47" y="191" width="468" height="54"/></clipPath>
    <style>
      .mono{{font-family:'Cascadia Mono',Consolas,'DejaVu Sans Mono',monospace}}
      .jp{{font-family:'Yu Gothic','Hiragino Sans','Noto Sans CJK JP',sans-serif;font-weight:700}}
      .serif{{font-family:'Times New Roman',Times,'Liberation Serif',serif;font-weight:700}}
      .box{{fill:#FF9A1F;fill-opacity:.06;stroke:#FF9A1F;stroke-width:2}}
      .name{{fill:#FF9A1F;font-size:12px;font-weight:700;text-anchor:middle}}
      .ok{{fill:#3DFF5A;font-size:24px;text-anchor:middle;letter-spacing:6px}}
      .ng{{fill:#FF2A1A;font-size:24px;text-anchor:middle;letter-spacing:6px}}
      .wait{{fill:#FF9A1F;font-size:15px;text-anchor:middle;letter-spacing:2px}}
      .dim{{fill:#6B3A0A}}
    </style>
  </defs>

  <rect width="{W}" height="{H}" fill="#000"/>
  <rect width="{W}" height="{H}" fill="url(#hex)" opacity=".09"/>
  <rect width="{W}" height="{H}" fill="url(#hex)" opacity=".45" mask="url(#ripple)"/>

  <!-- header -->
  <text x="40" y="28" class="mono dim" font-size="12" xml:space="preserve">CODE:473   FILE:PILOT_DATA   EXTENTION:3023   EX_MODE:OFF   PRIORITY:AAA</text>
  <line x1="40" y1="38" x2="600" y2="38" stroke="#6B3A0A"/>
  <text x="22" y="70" class="jp" font-size="14" fill="#FF2A1A" style="writing-mode:vertical-rl">特務機関</text>

  <!-- title + RGB glitch -->
  <g transform="translate(44,138) scale(.62,1)">
    <g opacity="0">
      <text x="-5" class="serif" font-size="78" fill="#FF2A1A" opacity=".8">IMNOTOKSHINJI</text>
      <text x="5" y="2" class="serif" font-size="78" fill="#3BA0FF" opacity=".8">IMNOTOKSHINJI</text>
      <animate attributeName="opacity" values="0;1;0;1;0;1;0" keyTimes="{kt(0,4.9,5.0,5.08,5.16,7.3,7.38)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
    </g>
    <text class="serif" font-size="78" fill="#F4EEE4">IMNOTOKSHINJI
      <animate attributeName="x" values="0;4;0;-3;0" keyTimes="{kt(0,4.9,5.0,7.3,7.38)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/></text>
  </g>

  <!-- typed subtitle + cursor -->
  <text x="46" y="168" class="mono" font-size="14" fill="#FF9A1F" clip-path="url(#type)">CYBERSECURITY // PENTEST // BUG HUNTING // PYTHON</text>
  <rect x="46" y="156" width="9" height="15" fill="#FF9A1F">
    <animate attributeName="x" values="46;46;512;512" keyTimes="{kt(0,.4,2.2,T)}" dur="{T}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0;1" dur=".8s" repeatCount="indefinite" calcMode="discrete"/>
  </rect>

  <!-- sync graph (continuous scroll) -->
  <text x="46" y="184" class="mono dim" font-size="10">SYNC RATIO</text>{sync_txt}
  <text x="515" y="184" class="mono dim" font-size="10" text-anchor="end">HARMONICS: NORMAL<animate attributeName="opacity" values="1;0;1" keyTimes="{kt(0,EMG0,EMG1)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/></text>
  <text x="515" y="184" class="mono" font-size="10" fill="#FF2A1A" font-weight="700" text-anchor="end" opacity="0">HARMONICS: ERROR<animate attributeName="opacity" values="0;1;0" keyTimes="{kt(0,EMG0,EMG1)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/></text>
  <rect x="46" y="190" width="470" height="56" fill="none" stroke="#6B3A0A"/>
  <g stroke="#6B3A0A" stroke-opacity=".55">{"".join(f'<line x1="{46+i*470/6:.1f}" y1="190" x2="{46+i*470/6:.1f}" y2="246"/>' for i in range(1,6))}<line x1="46" y1="218" x2="516" y2="218"/></g>
  <g clip-path="url(#graph)">
    <g transform="translate(46,0)">
      <polyline fill="none" stroke="#3DFF5A" stroke-width="1.6" filter="url(#glow)" points="{pts}">
        <animateTransform attributeName="transform" type="translate" from="0 0" to="-470 0" dur="6s" repeatCount="indefinite"/>
        <animate attributeName="stroke" values="#3DFF5A;#3DFF5A;#FF2A1A;#FF2A1A;#3DFF5A" keyTimes="{kt(0,EMG0,EMG0+.01,EMG1,EMG1+.01)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
      </polyline>
    </g>
  </g>

  <!-- MAGI -->
  <g class="mono">
    <line x1="800" y1="110" x2="800" y2="117" stroke="#FF9A1F" stroke-width="1.5"/>
    <line x1="800" y1="141" x2="800" y2="210" stroke="#FF9A1F" stroke-width="1.5"/>
    <line x1="780" y1="175" x2="820" y2="175" stroke="#FF9A1F" stroke-width="1.5"/>
    {box("740,40 875,40 875,96 861,110 725,110 725,54", 800, 40, "BALTHASAR-2", "BUG BOUNTY", 2.9)}
    {box("664,140 780,140 780,196 766,210 650,210 650,154", 715, 140, "CASPER-3", "PYTHON", 3.6, ok=False)}
    {box("834,140 950,140 950,196 936,210 820,210 820,154", 885, 140, "MELCHIOR-1", "PENTEST", 2.2)}
    <text x="800" y="136" class="serif" font-size="24" fill="#F4EEE4" text-anchor="middle">MAGI</text>
    <text x="625" y="62" class="jp" font-size="14" fill="#FF9A1F">提訴</text>
    <text x="625" y="88" class="jp" font-size="14" fill="#FF9A1F">決議</text>
    <g opacity="0">
      <rect x="620" y="96" width="40" height="22" fill="none" stroke="#3DFF5A"/>
      <text x="624" y="113" class="jp" font-size="14" fill="#3DFF5A" filter="url(#glow)">承認</text>
      <text x="620" y="134" class="mono" font-size="9" fill="#3DFF5A">2/3</text>
      <animate attributeName="opacity" values="0;0;1;1" keyTimes="{kt(0,4.2,4.21,T)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
    </g>
  </g>

  <!-- footer -->
  <text x="46" y="270" class="mono" font-size="11" fill="#FF9A1F">GOD'S IN HIS HEAVEN. ALL'S RIGHT WITH THE WORLD.</text>
  <svg x="46" y="282" width="470" height="8"><rect x="-48" width="600" height="8" fill="url(#hazard)"><animateTransform attributeName="transform" type="translate" from="0 0" to="24 0" dur="2s" repeatCount="indefinite"/></rect></svg>
  <g transform="translate(905,256)">
    <polygon points="12,0 36,0 48,16 36,32 12,32 0,16" fill="#FF2A1A" opacity=".35">
      <animate attributeName="opacity" values=".35;.35;1;.2;1;.2;1;.35" keyTimes="{kt(0,EMG0,EMG0+.3,EMG0+.6,EMG0+.9,EMG0+1.2,EMG0+1.5,EMG1)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
    </polygon>
    <text x="24" y="22" class="jp" font-size="12" fill="#000" text-anchor="middle">警告</text>
  </g>
  <text x="895" y="277" class="mono" font-size="11" fill="#FF2A1A" text-anchor="end" font-weight="700">EMERGENCY</text>

  <!-- ANGEL ALERT -->
  <g opacity="0">
    <rect width="{W}" height="{H}" fill="#FF2A1A" fill-opacity=".10"/>
    <rect x="6" y="6" width="{W-12}" height="{H-12}" fill="none" stroke="#FF2A1A" stroke-width="4">
      <animate attributeName="stroke-opacity" values="1;.15;1" dur=".5s" repeatCount="indefinite" calcMode="discrete"/>
    </rect>
    <rect x="0" y="112" width="{W}" height="76" fill="#FF2A1A" fill-opacity=".9"/>
    <svg x="0" y="112" width="{W}" height="9"><rect x="-48" width="{W+96}" height="9" fill="url(#hazardR)"><animateTransform attributeName="transform" type="translate" from="0 0" to="24 0" dur=".6s" repeatCount="indefinite"/></rect></svg>
    <svg x="0" y="179" width="{W}" height="9"><rect x="-48" width="{W+96}" height="9" fill="url(#hazardR)"><animateTransform attributeName="transform" type="translate" from="24 0" to="0 0" dur=".6s" repeatCount="indefinite"/></rect></svg>
    <text x="300" y="171" class="jp" font-size="46" fill="#000" text-anchor="middle" letter-spacing="14">警告</text>
    <text x="390" y="148" class="mono" font-size="20" fill="#000" font-weight="700">PATTERN : BLUE</text>
    <text x="390" y="172" class="mono" font-size="16" fill="#000" font-weight="700">ANGEL DETECTED — 使徒 接近中</text>
    <animate attributeName="opacity" values="0;0;1;0;1;1;0" keyTimes="{kt(0,EMG0,EMG0+.01,EMG0+.12,EMG0+.22,EMG1,EMG1+.01)}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>
  </g>

  <!-- CRT -->
  <rect x="0" y="-70" width="{W}" height="70" fill="url(#sweep)" pointer-events="none">
    <animate attributeName="y" values="-70;{H}" dur="5s" repeatCount="indefinite"/>
  </rect>
  <rect width="{W}" height="{H}" fill="url(#scan)" pointer-events="none"/>
  <rect width="{W}" height="{H}" fill="url(#vig)" pointer-events="none"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="#6B3A0A"/>
</svg>
'''
import os; open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','header.svg'),'w',encoding='utf-8').write(svg)
print(len(svg),"bytes")
