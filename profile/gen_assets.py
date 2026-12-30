"""Gera os SVGs fixos do perfil: cabeçalho, títulos, sobre, serviços, projetos e rodapé.

Execute sempre que alterar textos ou projetos em profile/content.py:

    python profile/gen_assets.py

Os cards dinâmicos de atividade ficam em profile/gen_stats.py e são atualizados
automaticamente todos os dias pelo GitHub Actions.
"""

from content import (
    ABOUT,
    FOOTER_LEFT,
    FOOTER_RIGHT,
    HIGHLIGHTS,
    INITIALS,
    NAME,
    PLACE,
    PROJECTS,
    PROJECTS_EMPTY_BADGE,
    PROJECTS_EMPTY_DESC,
    PROJECTS_EMPTY_TITLE,
    ROLE,
    SERVICES,
    TAGLINE,
    TITLES,
)
from theme import (
    ACCENT,
    ACCENT_DEEP,
    ACCENT_HOVER,
    BORDER,
    CARD,
    CARD_2,
    DIM,
    HEADER_BG,
    INK,
    MIST,
    MUTED,
    WIDTH,
    card_frame,
    esc,
    gradient_defs,
    svg,
    text_width,
    wrap,
    write,
)


def kmb_monogram(x: float, y: float, scale: float, primary_fill: str = "#FFFFFF", accent_fill: str = ACCENT) -> str:
    """Monograma geométrico oficial KMB (kmb-brand-kit): ligatura M-B e chevron '<' no K."""
    return f"""<g transform="translate({x:.2f}, {y:.2f}) scale({scale})">
  <g fill="{primary_fill}">
    <rect x="0" y="0" width="24" height="180"/>
    <rect x="130" y="0" width="24" height="180"/>
    <path fill-rule="evenodd" d="M 250 0 H 358 L 386 28 V 66 L 362 90 L 386 114 V 152 L 358 180 H 250 Z M 274 24 H 348 L 362 38 V 56 L 340 78 H 274 Z M 274 102 H 340 L 362 124 V 142 L 348 156 H 274 Z"/>
  </g>
  <g fill="{accent_fill}">
    <polygon points="104,0 104,34 48,90 104,146 104,180 24,100 24,80"/>
    <polygon points="154,0 202,48 250,0 250,34 202,82 154,34"/>
  </g>
</g>"""


def monogram_badge() -> str:
    """Card do monograma KMB baseado no kmb-banner-github.svg na paleta Guerra."""
    return f"""<g class="fade" transform="translate(34, 40)">
  <rect x="0" y="0" width="180" height="180" rx="30" fill="{CARD}" stroke="{ACCENT}" stroke-opacity="0.88" stroke-width="1.8"/>
  <rect x="7" y="7" width="166" height="166" rx="24" fill="{INK}" fill-opacity="0.92" stroke="{BORDER}" stroke-opacity="0.4"/>
  <circle cx="136" cy="28" r="3.8" fill="{ACCENT}" fill-opacity="0.35"/>
  <circle cx="151" cy="28" r="3.8" fill="{ACCENT}"/>
  {kmb_monogram(24.38, 60, 0.34, primary_fill="#FFFFFF", accent_fill=ACCENT)}
  <rect x="64" y="138" width="52" height="2.5" rx="1.25" fill="url(#line)"/>
  <text class="mono" x="90" y="158" font-size="10.5" font-weight="600" fill="{DIM}" text-anchor="middle" letter-spacing="2">PROTHEUS · DEV</text>
</g>"""


def header() -> str:
    w, h = WIDTH, 260
    style = """
  .blob-a { animation: drift-a 14s ease-in-out infinite alternate; }
  .blob-b { animation: drift-b 18s ease-in-out infinite alternate; }
  .bar { animation: grow 1.6s cubic-bezier(.2,.8,.2,1) both .3s; transform-origin: 0 0; }
  .fade { animation: fade .9s ease-out both; }
  .fade-2 { animation: fade .9s ease-out both .25s; }
  .fade-3 { animation: fade .9s ease-out both .5s; }
  .cursor { animation: blink 1.1s steps(1) infinite; }
  @keyframes drift-a { from { transform: translate(0,0); } to { transform: translate(85px,28px); } }
  @keyframes drift-b { from { transform: translate(0,0); } to { transform: translate(-105px,-18px); } }
  @keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
  @keyframes fade { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
  @keyframes blink { 50% { opacity: 0; } }
"""
    tx = 246
    body = f"""{gradient_defs()}
<defs>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="18"/></clipPath>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="52"/></filter>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{BORDER}" stroke-opacity="0.16"/>
  </pattern>
  <radialGradient id="goldAmbient" cx="72%" cy="32%" r="55%">
    <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.20"/>
    <stop offset="55%" stop-color="{ACCENT}" stop-opacity="0.04"/>
    <stop offset="100%" stop-color="{INK}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="bottomRule" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.28"/>
    <stop offset="45%" stop-color="{ACCENT}" stop-opacity="0.95"/>
    <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0.35"/>
  </linearGradient>
</defs>
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{INK}"/>
  <rect width="{w}" height="{h}" fill="url(#grid)"/>
  <rect width="{w}" height="{h}" fill="url(#goldAmbient)"/>
  <g filter="url(#blur)">
    <circle class="blob-a" cx="635" cy="34" r="118" fill="{ACCENT_DEEP}" opacity="0.26"/>
    <circle class="blob-b" cx="815" cy="222" r="108" fill="{ACCENT}" opacity="0.18"/>
    <circle cx="115" cy="222" r="85" fill="{HEADER_BG}" opacity="0.65"/>
  </g>
  <rect x="0" y="{h - 3}" width="{w}" height="3" fill="url(#bottomRule)"/>
</g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{BORDER}" stroke-opacity="0.55"/>
{monogram_badge()}
<g class="fade-2">
  <text x="{tx}" y="96" font-size="44" font-weight="800" fill="{MIST}" letter-spacing="-0.8">{esc(NAME)}</text>
  <text x="{tx + 2}" y="132" font-size="20.5" font-weight="700" fill="url(#line)">{esc(ROLE)}</text>
  <rect class="bar" x="{tx + 2}" y="148" width="128" height="3" rx="1.5" fill="url(#line)"/>
</g>
<g class="fade-3">
  <text x="{tx + 2}" y="182" font-size="16" fill="{MUTED}">{esc(TAGLINE)}</text>
  <text class="mono" x="{tx + 2}" y="214" font-size="13" fill="{DIM}"><tspan fill="{ACCENT}">~</tspan> {esc(PLACE)}<tspan class="cursor" fill="{ACCENT}"> ▍</tspan></text>
</g>"""
    return svg(w, h, body, f"{INITIALS} — {NAME}, {ROLE}. {TAGLINE}.", style)


def title(number: str, label: str) -> str:
    w, h = WIDTH, 54
    label_w = text_width(label, 22) + 12
    start = min(66 + label_w + 18, w - 90)
    style = f"""
  .title-num {{ fill: {ACCENT}; }}
  .title-text {{ fill: {MIST}; }}
  .title-rule {{ fill: {BORDER}; fill-opacity: 0.55; }}
  @media (prefers-color-scheme: light) {{
    .title-num {{ fill: {ACCENT_DEEP}; }}
    .title-text {{ fill: #1A1A1A; }}
    .title-rule {{ fill: #D4D4D4; fill-opacity: 1; }}
  }}
"""
    body = f"""{gradient_defs()}
<text class="mono title-num" x="2" y="35" font-size="15" font-weight="700">{esc(number)} /</text>
<text class="title-text" x="62" y="36" font-size="22" font-weight="600">{esc(label)}</text>
<rect class="title-rule" x="{start:.0f}" y="28" width="{w - start - 2:.0f}" height="1"/>
<rect x="{start:.0f}" y="27.5" width="64" height="2" rx="1" fill="url(#line)"/>"""
    return svg(w, h, body, f"{number} / {label}", style)


def check_icon(x: float, y: float) -> str:
    return (
        f'<circle cx="{x}" cy="{y}" r="9" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-opacity="0.55"/>'
        f'<path d="M{x - 4} {y} l3 3 l5 -6" fill="none" stroke="{ACCENT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def about_card() -> str:
    w = WIDTH
    left_w = 460
    lines = wrap(ABOUT, 15.5, left_w)
    h = max(72 + len(lines) * 26 + 28, 214)
    text = "".join(
        f'<text x="32" y="{78 + i * 26}" font-size="15.5" fill="{MIST}" fill-opacity="0.94">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )
    hx = 32 + left_w + 40
    items = "".join(
        f'{check_icon(hx + 9, 82 + i * 40)}'
        f'<text x="{hx + 28}" y="{87 + i * 40}" font-size="14" fill="{MIST}">{esc(item)}</text>'
        for i, item in enumerate(HIGHLIGHTS)
    )
    body = f"""{gradient_defs()}
{card_frame(w, h)}
<text class="mono" x="32" y="42" font-size="13" fill="{DIM}"><tspan fill="{ACCENT}">$</tspan> whoami</text>
{text}
<rect x="{hx - 22}" y="54" width="1" height="{h - 86}" fill="{BORDER}" fill-opacity="0.45"/>
<text class="mono" x="{hx}" y="42" font-size="13" fill="{DIM}"><tspan fill="{ACCENT}">$</tspan> foco atual</text>
{items}"""
    return svg(w, h, body, ABOUT + " " + ". ".join(HIGHLIGHTS) + ".")


def service_icon(kind: str, x: float, y: float) -> str:
    s = f'fill="none" stroke="{ACCENT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    shapes = {
        "erp": (
            f'<polygon points="{x + 13},{y + 1} {x + 25},{y + 7} {x + 13},{y + 13} {x + 1},{y + 7}" {s}/>'
            f'<path d="M{x + 1} {y + 13}l12 6 12-6M{x + 1} {y + 19}l12 6 12-6" {s}/>'
        ),
        "data": (
            f'<ellipse cx="{x + 13}" cy="{y + 5}" rx="11" ry="4" {s}/>'
            f'<path d="M{x + 2} {y + 5}v14c0 2.2 4.9 4 11 4s11-1.8 11-4V{y + 5}" {s}/>'
            f'<path d="M{x + 2} {y + 12}c0 2.2 4.9 4 11 4s11-1.8 11-4" {s}/>'
        ),
        "web": (
            f'<rect x="{x}" y="{y + 2}" width="26" height="20" rx="3" {s}/>'
            f'<path d="M{x} {y + 8}h26" {s}/>'
            f'<circle cx="{x + 4.5}" cy="{y + 5}" r="0.9" fill="{ACCENT}"/>'
            f'<circle cx="{x + 8}" cy="{y + 5}" r="0.9" fill="{ACCENT}"/>'
            f'<path d="M{x + 9} {y + 13}l-3 2.5 3 2.5M{x + 17} {y + 13}l3 2.5-3 2.5" {s}/>'
        ),
        "auto": (
            f'<path d="M{x + 15} {y + 1}L{x + 5} {y + 14}h8l-2 10 10-13h-8z" {s}/>'
        ),
    }
    return shapes[kind]


def services_card() -> str:
    w, h = WIDTH, 232
    cw, ch = (w - 48) / 2, 92
    parts = []
    for i, (icon, name, text) in enumerate(SERVICES):
        x = 24 + (i % 2) * cw
        y = 24 + (i // 2) * ch
        lines = wrap(text, 14.5, cw - 108)
        desc = "".join(
            f'<text x="{x + 82}" y="{y + 52 + j * 19}" font-size="14.5" fill="{MUTED}">{esc(line)}</text>'
            for j, line in enumerate(lines)
        )
        parts.append(
            f"""
<rect x="{x + 14}" y="{y + 12}" width="50" height="50" rx="12" fill="{CARD_2}" stroke="{ACCENT}" stroke-opacity="0.4"/>
{service_icon(icon, x + 26, y + 25)}
<text x="{x + 82}" y="{y + 30}" font-size="17" font-weight="600" fill="{MIST}">{esc(name)}</text>
{desc}"""
        )
    grid = (
        f'<rect x="{w / 2:.0f}" y="34" width="1" height="{h - 68}" fill="{BORDER}" fill-opacity="0.4"/>'
        f'<rect x="38" y="{h / 2:.0f}" width="{w - 76}" height="1" fill="{BORDER}" fill-opacity="0.4"/>'
    )
    body = f"{card_frame(w, h)}\n{grid}" + "".join(parts)
    alt = "; ".join(f"{n}: {t}" for _, n, t in SERVICES)
    return svg(w, h, body, alt)


def chip(x: float, y: float, label: str) -> tuple[str, float]:
    cw = text_width(label, 11.5) * 1.08 + 18
    return (
        f'<rect x="{x}" y="{y}" width="{cw:.1f}" height="22" rx="11" fill="{CARD_2}" stroke="{BORDER}" stroke-opacity="0.55"/>'
        f'<text class="mono" x="{x + cw / 2:.1f}" y="{y + 15}" font-size="11.5" fill="{MIST}" fill-opacity="0.9" text-anchor="middle">{esc(label)}</text>',
        cw,
    )


def project_card(tag: str, name: str, desc: str, stack: list[str], badge: str) -> str:
    w, h = 434, 214
    lines = wrap(desc, 13.5, w - 56)[:3]
    desc_svg = "".join(
        f'<text x="26" y="{98 + i * 20}" font-size="13.5" fill="{MUTED}">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )
    chips, x = [], 26.0
    for item in stack:
        c, cw = chip(x, h - 44, item)
        chips.append(c)
        x += cw + 8
    bw = text_width(badge, 10.5) * 1.18 + 30
    live = badge not in {"VÍDEO", "PRIVADO", "EM BREVE"}
    dot = ACCENT if live else ACCENT_HOVER
    style = ".pulse { animation: pulse 2.2s ease-in-out infinite; } @keyframes pulse { 50% { opacity: .25; } }"
    body = f"""{gradient_defs()}
<clipPath id="round"><rect width="{w}" height="{h}" rx="14"/></clipPath>
{card_frame(w, h)}
<rect x="0" y="0" width="{w}" height="3" fill="url(#line)" opacity="0.95" clip-path="url(#round)"/>
<text class="mono" x="26" y="38" font-size="11.5" fill="{ACCENT}" letter-spacing="0.4">{esc(tag.upper())}</text>
<rect x="{w - 24 - bw:.1f}" y="22" width="{bw:.1f}" height="24" rx="12" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-opacity="0.45"/>
<circle class="{'pulse' if live else ''}" cx="{w - 24 - bw + 13:.1f}" cy="34" r="3.5" fill="{dot}"/>
<text class="mono" x="{w - 24 - bw + 23:.1f}" y="38" font-size="10.5" font-weight="700" fill="{MIST}">{esc(badge)}</text>
<text x="26" y="72" font-size="22" font-weight="700" fill="{MIST}">{esc(name)}</text>
<text x="{w - 30}" y="72" font-size="18" fill="{DIM}" text-anchor="end">↗</text>
{desc_svg}
{''.join(chips)}"""
    return svg(w, h, body, f"{name}: {desc} Tecnologias: {', '.join(stack)}.", style)


def projects_empty_card() -> str:
    """Card limpo exibido enquanto PROJECTS estiver vazio."""
    w, h = WIDTH, 146
    lines = wrap(PROJECTS_EMPTY_DESC, 14.5, w - 160)
    desc_svg = "".join(
        f'<text x="32" y="{94 + i * 21}" font-size="14.5" fill="{MUTED}">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )
    bw = text_width(PROJECTS_EMPTY_BADGE, 10.5) * 1.18 + 32
    style = ".pulse { animation: pulse 2.4s ease-in-out infinite; } @keyframes pulse { 50% { opacity: .25; } }"
    body = f"""{gradient_defs()}
<clipPath id="empty-round"><rect width="{w}" height="{h}" rx="14"/></clipPath>
{card_frame(w, h)}
<rect x="0" y="0" width="{w}" height="3" fill="url(#line)" opacity="0.9" clip-path="url(#empty-round)"/>
<text class="mono" x="32" y="38" font-size="12.5" fill="{DIM}"><tspan fill="{ACCENT}">$</tspan> ls ./projetos</text>
<rect x="{w - 32 - bw:.1f}" y="22" width="{bw:.1f}" height="24" rx="12" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-opacity="0.45"/>
<circle class="pulse" cx="{w - 32 - bw + 13:.1f}" cy="34" r="3.5" fill="{ACCENT}"/>
<text class="mono" x="{w - 32 - bw + 23:.1f}" y="38" font-size="10.5" font-weight="700" fill="{MIST}">{esc(PROJECTS_EMPTY_BADGE)}</text>
<text x="32" y="68" font-size="20" font-weight="700" fill="{MIST}">{esc(PROJECTS_EMPTY_TITLE)}</text>
<text x="{w - 34}" y="68" font-size="18" fill="{DIM}" text-anchor="end">↗</text>
{desc_svg}"""
    return svg(w, h, body, f"{PROJECTS_EMPTY_TITLE}. {PROJECTS_EMPTY_DESC}", style)


def footer() -> str:
    w, h = WIDTH, 98
    style = f"""
  .sweep {{ animation: sweep 6s linear infinite; }}
  .footer-rule {{ fill: {BORDER}; fill-opacity: 0.55; }}
  .footer-text {{ fill: {MUTED}; }}
  .footer-dot {{ fill: {ACCENT}; }}
  .mark-primary {{ fill: {MIST}; }}
  .mark-accent {{ fill: {ACCENT}; }}
  @media (prefers-color-scheme: light) {{
    .footer-rule {{ fill: #D4D4D4; fill-opacity: 1; }}
    .footer-text {{ fill: #595959; }}
    .footer-dot {{ fill: {ACCENT_DEEP}; }}
    .mark-primary {{ fill: #1A1A1A; }}
    .mark-accent {{ fill: {ACCENT_DEEP}; }}
  }}
  @keyframes sweep {{ from {{ transform: translateX(-200px); }} to {{ transform: translateX(1080px); }} }}
"""
    mini_mark = """<g transform="translate(418.77, 34.00) scale(0.11)">
  <g class="mark-primary">
    <rect x="0" y="0" width="24" height="180"/>
    <rect x="130" y="0" width="24" height="180"/>
    <path fill-rule="evenodd" d="M 250 0 H 358 L 386 28 V 66 L 362 90 L 386 114 V 152 L 358 180 H 250 Z M 274 24 H 348 L 362 38 V 56 L 340 78 H 274 Z M 274 102 H 340 L 362 124 V 142 L 348 156 H 274 Z"/>
  </g>
  <g class="mark-accent">
    <polygon points="104,0 104,34 48,90 104,146 104,180 24,100 24,80"/>
    <polygon points="154,0 202,48 250,0 250,34 202,82 154,34"/>
  </g>
</g>"""
    body = f"""{gradient_defs()}
<defs>
  <linearGradient id="glow" x1="0" x2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{ACCENT}"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </linearGradient>
</defs>
<rect class="footer-rule" x="0" y="16" width="{w}" height="1"/>
<rect class="sweep" x="0" y="15.5" width="180" height="2" fill="url(#glow)"/>
{mini_mark}
<text class="footer-text" x="{w / 2}" y="78" font-size="14.5" text-anchor="middle">{esc(FOOTER_LEFT)} <tspan class="footer-dot">·</tspan> {esc(FOOTER_RIGHT)}</text>"""
    return svg(w, h, body, f"{INITIALS} · {FOOTER_LEFT} · {FOOTER_RIGHT}", style)


def main() -> None:
    print("Gerando SVGs fixos do perfil:")
    write("header.svg", header())
    for key, number, label in TITLES:
        write(f"title-{key}.svg", title(number, label))
    write("about.svg", about_card())
    write("services.svg", services_card())
    if PROJECTS:
        for key, tag, name, desc, stack, badge in PROJECTS:
            write(f"project-{key}.svg", project_card(tag, name, desc, stack, badge))
    else:
        write("projects-empty.svg", projects_empty_card())
    write("footer.svg", footer())


if __name__ == "__main__":
    main()
