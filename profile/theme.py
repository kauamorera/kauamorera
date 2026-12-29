"""Paleta de cores, tipografia e utilitários compartilhados pelos SVGs do perfil.

Visual escuro em azul e ciano, pensado para manter alto contraste no GitHub
tanto no tema escuro quanto no tema claro.
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
WIDTH = 880

# Paleta principal (escuro + azul/ciano)
INK = "#0B0F17"
CARD = "#10141C"
CARD_2 = "#141A26"
BORDER = "#D7E2EA"  # usado com baixa opacidade
MIST = "#D7E2EA"
MUTED = "#8B98A8"
DIM = "#5B6676"

BLUE = "#1D4ED8"
BLUE_LIGHT = "#3B82F6"
NAVY = "#1E3A8A"
CYAN = "#38BDF8"
SKY = "#0284C7"

# O GitHub renderiza SVGs via <img>, então fontes externas não são carregadas.
FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, 'SFMono-Regular', monospace"


def esc(text: str) -> str:
    """Escapa texto para uso seguro dentro de elementos XML/SVG."""
    return escape(str(text), quote=True)


def svg(width: int, height: int, body: str, title: str, extra_style: str = "") -> str:
    """Envolve o conteúdo em um documento SVG acessível com estilos base."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="t">
<title id="t">{esc(title)}</title>
<style>
  text {{ font-family: {FONT}; }}
  .mono {{ font-family: {MONO}; }}
  {extra_style}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
{body}
</svg>
"""


def gradient_defs() -> str:
    """Gradientes padrão da identidade azul/ciano."""
    return f"""<defs>
  <linearGradient id="brand" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#020B1F"/>
    <stop offset="0.38" stop-color="{BLUE}"/>
    <stop offset="0.74" stop-color="{NAVY}"/>
    <stop offset="1" stop-color="{SKY}"/>
  </linearGradient>
  <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{BLUE_LIGHT}"/>
    <stop offset="1" stop-color="{CYAN}"/>
  </linearGradient>
</defs>"""


def text_width(text: str, size: float) -> float:
    """Estimativa de largura de texto em fonte sem serifa para quebra de linha e chips."""
    wide = sum(1 for c in text if c in "MWmw@%ÀÁÂÃÉÊÍÓÔÕÚ")
    narrow = sum(1 for c in text if c in "iljt.,:;'|!I ()[]/-·")
    normal = len(text) - wide - narrow
    return size * (0.56 * normal + 0.78 * wide + 0.30 * narrow)


def wrap(text: str, size: float, max_width: float) -> list[str]:
    """Quebra o texto em linhas respeitando uma largura máxima aproximada em px."""
    lines: list[str] = []
    current = ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if current and text_width(candidate, size) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def card_frame(width: int, height: int, radius: int = 14) -> str:
    """Moldura padrão de card escuro com borda sutil."""
    return (
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{radius}" '
        f'fill="{CARD}" stroke="{BORDER}" stroke-opacity="0.14"/>'
    )


def write(name: str, content: str) -> None:
    """Salva um arquivo SVG dentro da pasta profile/."""
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"  {name}")
