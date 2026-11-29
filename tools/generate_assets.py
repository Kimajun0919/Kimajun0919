"""Generate profile SVG assets in the LIGHT OF LIFE visual language.

Dark stage, a single beam of light, warm-silver headings.
Run: python3 tools/generate_assets.py  (writes into ./assets)
"""
import base64
from pathlib import Path

ICONS = Path(__file__).resolve().parent / "icons"

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "Pretendard, 'Pretendard Variable', 'Apple SD Gothic Neo', 'Noto Sans KR', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"

BG = "#0B0B0C"
LINE = "#FFFFFF"
DIM = "#8C887F"
BODY = "#C9C4B8"
FAINT = "#5E5B55"

STATUS = {
    "LIVE": ("#F3EEE2", "LIVE"),
    "BUILDING": ("#D9B98A", "IN DEVELOPMENT"),
    "COMMISSIONED": ("#B9C2C9", "COMMISSIONED"),
}


def defs(uid: str, w: int, h: int, beam_x: float, beam_y: float) -> str:
    return f"""<defs>
  <linearGradient id="silver-{uid}" x1="0" y1="0" x2="0.35" y2="1">
    <stop offset="0" stop-color="#FFFFFF"/>
    <stop offset="0.48" stop-color="#F3EEE2"/>
    <stop offset="1" stop-color="#CDC5B6" stop-opacity="0.82"/>
  </linearGradient>
  <radialGradient id="beam-{uid}" cx="{beam_x}" cy="{beam_y}" r="0.75" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="#F3EEE2" stop-opacity="0.16"/>
    <stop offset="0.45" stop-color="#F3EEE2" stop-opacity="0.04"/>
    <stop offset="1" stop-color="#F3EEE2" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="edge-{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.22"/>
    <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.06"/>
    <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.12"/>
  </linearGradient>
  <clipPath id="clip-{uid}"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>"""


def frame(uid: str, w: int, h: int) -> str:
    return (
        f'<g clip-path="url(#clip-{uid})">'
        f'<rect width="{w}" height="{h}" fill="{BG}"/>'
        f'<rect width="{w}" height="{h}" fill="url(#beam-{uid})"/>'
        f"</g>"
        f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="21.5" fill="none" stroke="url(#edge-{uid})"/>'
    )


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- hero
def hero() -> str:
    w, h, uid = 1280, 420, "hero"
    steps = ["Discover", "Define", "Design", "Build", "Verify"]
    rows = []
    y0 = 118
    for i, s in enumerate(steps):
        y = y0 + i * 52
        last = i == len(steps) - 1
        rows.append(
            f'<text x="928" y="{y}" fill="{FAINT}" font-size="12" font-weight="600" letter-spacing="1">0{i+1}</text>'
            f'<text x="968" y="{y}" fill="{"url(#silver-hero)" if last else BODY}" font-size="21" font-weight="{600 if last else 500}" letter-spacing="-0.3">{s}</text>'
        )
        if not last:
            rows.append(f'<path d="M928 {y+20}H1210" stroke="{LINE}" stroke-opacity="0.07"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">Hajun Kim — Design experiences. Connect possibilities.</title>
<desc id="d">CEO &amp; Experience Architect at LIGHT OF LIFE. Discover, define, design, build, verify.</desc>
{defs(uid, w, h, 0.08, -0.15)}
{frame(uid, w, h)}
<path d="M880 64V356" stroke="{LINE}" stroke-opacity="0.08"/>
<g font-family="{FONT}">
  <text x="64" y="78" fill="{DIM}" font-size="13" font-weight="600" letter-spacing="2.6">HAJUN KIM  ·  LIGHT OF LIFE</text>
  <text x="60" y="178" fill="url(#silver-hero)" font-size="66" font-weight="700" letter-spacing="-3">Design experiences.</text>
  <text x="60" y="254" fill="url(#silver-hero)" font-size="66" font-weight="700" letter-spacing="-3">Connect possibilities.</text>
  <path d="M64 304H104" stroke="#F3EEE2" stroke-opacity="0.6" stroke-width="2"/>
  <text x="122" y="310" fill="{BODY}" font-size="19" font-weight="600" letter-spacing="-0.2">CEO &amp; Experience Architect</text>
  <text x="64" y="352" fill="{DIM}" font-size="15" font-weight="400">사람이 겪는 문제를 발견하고, 경험을 설계해 현실로 구현합니다.</text>
  <text x="928" y="80" fill="{DIM}" font-size="12" font-weight="600" letter-spacing="2.4">HOW I WORK</text>
  {''.join(rows)}
</g>
</svg>
"""


# ---------------------------------------------------------------- cards
def glyph(kind: str) -> str:
    s = 'stroke="#E6DFD0" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "brand":  # three linked circles: Prompt · AI TEST · PII
        return (f'<g {s} stroke-width="2.2"><circle cx="560" cy="128" r="34"/><circle cx="612" cy="128" r="34"/>'
                f'<circle cx="586" cy="172" r="34"/></g>')
    if kind == "test":  # checklist
        rows = ""
        for i, ok in enumerate([True, True, False]):
            y = 98 + i * 38
            mark = f'<path d="M532 {y+2}l7 7 13-14"/>' if ok else f'<circle cx="541" cy="{y+2}" r="7"/>'
            rows += mark + f'<path d="M572 {y+2}H{652 - i*18}"/>'
        return f'<g {s} stroke-width="2.4">{rows}</g>'
    if kind == "pii":  # document with masked lines
        return (f'<g {s} stroke-width="2.2"><path d="M540 80h66l28 28v100h-94z"/><path d="M606 80v28h28"/>'
                f'<path d="M558 132H616M558 156H600M558 180H612"/></g>'
                f'<rect x="572" y="149" width="34" height="14" rx="4" fill="#E6DFD0" fill-opacity="0.85"/>')
    if kind == "lens":  # perspectives
        return (f'<g {s} stroke-width="2.2"><path d="M520 140c24-40 112-40 136 0c-24 40-112 40-136 0z"/>'
                f'<circle cx="588" cy="140" r="20"/><path d="M588 92V78M550 100l-8-10M626 100l8-10"/></g>')
    if kind == "flow":  # workflow nodes
        return (f'<g {s} stroke-width="2.2"><rect x="516" y="96" width="44" height="30" rx="8"/>'
                f'<rect x="608" y="96" width="44" height="30" rx="8"/><rect x="562" y="160" width="44" height="30" rx="8"/>'
                f'<path d="M560 111h48M630 126l-30 34M538 126l30 34"/></g>')
    if kind == "wave":
        pts = [0, 18, -26, 40, -14, 30, -38, 22, -10, 34, -20, 12, 0]
        d = "M512 140" + "".join(f" L{512 + i*13} {140 - v}" for i, v in enumerate(pts))
        return f'<g {s} stroke-width="2.4"><path d="{d}"/><path d="M512 196H668" stroke-opacity="0.35"/></g>'
    return ""


def card(uid: str, eyebrow: str, status: str, name: str, sub: str, foot: str, kind: str) -> str:
    w, h = 720, 300
    color, label = STATUS[status]
    pill_w = 30 + len(label) * 8.1
    px = w - 36 - pill_w
    icon = ICONS / f"{kind}.png"
    if icon.exists():
        b64 = base64.b64encode(icon.read_bytes()).decode()
        g = (f'<clipPath id="ic-{uid}"><rect x="548" y="74" width="124" height="124" rx="30"/></clipPath>'
             f'<image href="data:image/png;base64,{b64}" x="548" y="74" width="124" height="124" clip-path="url(#ic-{uid})" preserveAspectRatio="xMidYMid slice"/>'
             f'<rect x="548.5" y="74.5" width="123" height="123" rx="29.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.14"/>')
    else:
        g = glyph(kind).replace("{u}", uid)
    name_size = 44 if len(name) <= 13 else 36
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{esc(name)} — {esc(sub)}</title>
<desc id="d">{esc(eyebrow)}. {label.title()}.</desc>
{defs(uid, w, h, 0.95, -0.1)}
{frame(uid, w, h)}
<g>{g}</g>
<g font-family="{FONT}">
  <text x="36" y="52" fill="{DIM}" font-size="11.5" font-weight="600" letter-spacing="1.8">{esc(eyebrow)}</text>
  <rect x="{px}" y="33" width="{pill_w}" height="26" rx="13" fill="{color}" fill-opacity="0.08" stroke="{color}" stroke-opacity="0.35"/>
  <circle cx="{px + 13}" cy="46" r="3" fill="{color}"/>
  <text x="{px + 22}" y="50" fill="{color}" font-size="10.5" font-weight="700" letter-spacing="1.2">{label}</text>
  <text x="34" y="150" fill="url(#silver-{uid})" font-size="{name_size}" font-weight="700" letter-spacing="-1.6">{esc(name)}</text>
  <text x="36" y="188" fill="{BODY}" font-size="17" font-weight="500">{esc(sub)}</text>
  <path d="M36 236H684" stroke="{LINE}" stroke-opacity="0.07"/>
  <text x="36" y="266" fill="{DIM}" font-size="11.5" font-weight="600" letter-spacing="1.6">{esc(foot)}</text>
</g>
</svg>
"""


# ---------------------------------------------------------------- footer
def footer() -> str:
    w, h, uid = 1280, 180, "foot"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">Let light shine out of darkness.</title>
{defs(uid, w, h, 0.5, -0.2)}
{frame(uid, w, h)}
<g font-family="{FONT}" text-anchor="middle">
  <text x="640" y="96" fill="url(#silver-foot)" font-size="40" font-weight="700" letter-spacing="-1.6">Let light shine out of darkness.</text>
  <text x="640" y="134" fill="{DIM}" font-size="12" font-weight="600" letter-spacing="2.6">LIGHT OF LIFE  ·  2 CORINTHIANS 4:6</text>
</g>
</svg>
"""



# ---------------------------------------------------------------- org (LIGHTOFLIFE-Lab)
def lab_hero() -> str:
    w, h, uid = 1280, 420, "lab"
    axes = [("PRODUCT", "Products · AI · AX", "LIVE", "#F3EEE2"),
            ("SPACE", "Space planning", "PLANNED", "#8C887F"),
            ("EXPERIENCE", "Film · Stage · Exhibition", "PLANNED", "#8C887F")]
    rows = []
    for i, (n, d, st, c) in enumerate(axes):
        y = 132 + i * 74
        rows.append(
            f'<text x="928" y="{y}" fill="{"url(#silver-lab)" if st == "LIVE" else BODY}" font-size="22" font-weight="700" letter-spacing="-0.4">{n}</text>'
            f'<circle cx="{1196}" cy="{y-7}" r="3.5" fill="{c}"/>'
            f'<text x="928" y="{y+24}" fill="{DIM}" font-size="13" font-weight="500">{d}  ·  {st.title()}</text>')
        if i < 2:
            rows.append(f'<path d="M928 {y+44}H1210" stroke="{LINE}" stroke-opacity="0.07"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">LIGHT OF LIFE — Shine a light on possibility.</title>
<desc id="d">Creative Venture Studio. Design experiences. Connect possibilities. Product, Space, Experience.</desc>
{defs(uid, w, h, 0.08, -0.15)}
{frame(uid, w, h)}
<path d="M880 64V356" stroke="{LINE}" stroke-opacity="0.08"/>
<g font-family="{FONT}">
  <text x="64" y="78" fill="{DIM}" font-size="13" font-weight="600" letter-spacing="2.6">LIGHTOFLIFE-LAB  ·  CREATIVE VENTURE STUDIO</text>
  <text x="60" y="178" fill="url(#silver-lab)" font-size="72" font-weight="700" letter-spacing="-3.2">Shine a light</text>
  <text x="60" y="258" fill="url(#silver-lab)" font-size="72" font-weight="700" letter-spacing="-3.2">on possibility.</text>
  <path d="M64 304H104" stroke="#F3EEE2" stroke-opacity="0.6" stroke-width="2"/>
  <text x="122" y="310" fill="{BODY}" font-size="19" font-weight="600" letter-spacing="-0.2">Design experiences. Connect possibilities.</text>
  <text x="64" y="352" fill="{DIM}" font-size="15" font-weight="400">온·오프라인을 아우르는 경험을 설계하고, 그 안의 문제를 해결합니다.</text>
  <text x="928" y="80" fill="{DIM}" font-size="12" font-weight="600" letter-spacing="2.4">THREE CONNECTED BUSINESSES</text>
  {''.join(rows)}
</g>
</svg>
"""


def principles() -> str:
    w, h, uid = 1280, 260, "prin"
    items = [("SEE", "Find the inconvenience", "불편함을 발견한다"),
             ("LIGHT", "Define the problem", "문제와 가능성을 정의한다"),
             ("REMOVE", "Design the flow", "장벽을 없애는 흐름을 설계한다"),
             ("ENABLE", "Connect and build", "기술·공간·콘텐츠로 구현한다"),
             ("DREAM", "Verify and carry on", "확인하고 다음 꿈으로 잇는다")]
    cols = []
    cw = (w - 128) / 5
    for i, (en, d, ko) in enumerate(items):
        x = 64 + i * cw
        cols.append(
            f'<text x="{x}" y="92" fill="{FAINT}" font-size="12" font-weight="600" letter-spacing="1">0{i+1}</text>'
            f'<text x="{x}" y="140" fill="url(#silver-prin)" font-size="34" font-weight="700" letter-spacing="-1.2">{en}</text>'
            f'<text x="{x}" y="176" fill="{BODY}" font-size="15" font-weight="600">{d}</text>'
            f'<text x="{x}" y="202" fill="{DIM}" font-size="13" font-weight="400">{ko}</text>')
        if i:
            cols.append(f'<path d="M{x-18} 72V212" stroke="{LINE}" stroke-opacity="0.07"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">SEE, LIGHT, REMOVE, ENABLE, DREAM</title>
{defs(uid, w, h, 0.5, -0.3)}
{frame(uid, w, h)}
<g font-family="{FONT}">
  <text x="64" y="50" fill="{DIM}" font-size="12" font-weight="600" letter-spacing="2.4">HOW WE WORK</text>
  {''.join(cols)}
</g>
</svg>
"""


CARDS = [
    ("chaltteok", "PRODUCT BRAND · AI SOLUTIONS", "LIVE", "CHALTTEOK", "찰떡 · AI that works the way you meant", "PROMPT  ·  AI TEST  ·  PII", "chaltteok"),
    ("aitest", "CHALTTEOK · ASSESSMENT", "LIVE", "CHALTTEOK AI TEST", "Real work tasks, real AI skills", "ASSESS  ·  PRACTICE  ·  GROW", "aitest"),
    ("good-seeseon", "NEWS WEB APP", "LIVE", "Good Seeseon", "좋은 시선 · News and the reasons behind it", "CONTEXT  ·  PERSPECTIVES  ·  SOURCES", "goodseeseon"),
    ("lol-ax-studio", "AX STUDIO", "LIVE", "LOL AX Studio", "Experience design, applied to work", "UNDERSTAND  ·  REMOVE  ·  AUTOMATE  ·  VERIFY", "lolax"),
    ("chaltteok-pii", "CHALTTEOK · DE-IDENTIFICATION", "BUILDING", "CHALTTEOK PII", "Keep the context, remove the personal data", "DETECT  ·  MASK  ·  REVIEW", "chaltteok-pii"),
    ("lvlance", "LIVE AUDIO MONITORING", "BUILDING", "Lvlance", "레벨런스 · Hear what's off, know what to check", "LISTEN  ·  DIAGNOSE  ·  SUGGEST EQ", "wave"),
]

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        OUT = Path(sys.argv[1])
    OUT.mkdir(parents=True, exist_ok=True)
    if "--org" in sys.argv:
        (OUT / "lab-hero.svg").write_text(lab_hero(), encoding="utf-8")
        (OUT / "lab-principles.svg").write_text(principles(), encoding="utf-8")
    (OUT / "profile-hero.svg").write_text(hero(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    for c in CARDS:
        (OUT / f"{c[0]}.svg").write_text(card(*c), encoding="utf-8")
    print("ok")
