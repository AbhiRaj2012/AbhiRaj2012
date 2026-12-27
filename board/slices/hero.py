from ..dotfont import dots, grid
from ..parts.chips import mcu
from ..parts.devices import led, usb
from ..text import block, text
from ..theme import BLACK, BLACK_HI, GLASS, GOLD, GREEN, INK, RED, SILK, SOFT
from ..traces import hole
from . import svg

STEP = 4


def _lcd(cfg, x, y, d):
    """Character LCD that types each pair of lines. Returns (svg, css, height)."""
    tw, th, n = 16 * 6 * d - d, 16 * d, len(cfg["lcd"])
    gx, gy = x + 24, y + 22
    px, py = gx + 14, gy + 12
    gw, gh = tw + 28, th + 24
    out = (
        f'<rect x="{x}" y="{y}" width="{gw + 48:.1f}" height="{gh + 44:.1f}" rx="6" fill="{BLACK}"/>'
        f'<rect x="{gx - 6}" y="{gy - 6}" width="{gw + 12:.1f}" height="{gh + 12:.1f}" rx="4" fill="{BLACK_HI}"/>'
        f'<rect x="{gx}" y="{gy}" width="{gw:.1f}" height="{gh:.1f}" rx="2" fill="{GLASS}"/>{grid(16, 2, px, py, d, "off")}'
    )
    for cx, cy in ((x + 11, y + 11), (x + gw + 37, y + 11), (x + 11, y + gh + 33), (x + gw + 37, y + gh + 33)):
        out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{GOLD}"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.4" fill="{BLACK}"/>'
    slot = 100 / n
    full = 16 * 6 * d
    css = (
        f".m{{opacity:0;animation:show {n * STEP}s step-end infinite}}@keyframes show{{0%{{opacity:1}}{slot:.3f}%{{opacity:0}}100%{{opacity:0}}}}"
        f".t1,.t2{{animation:{n * STEP}s infinite}}.t1{{animation-name:ta}}.t2{{animation-name:tb}}"
        f"@keyframes ta{{0%{{transform:scaleX(0);animation-timing-function:steps(16)}}{slot * .22:.3f}%,100%{{transform:scaleX(1)}}}}"
        f"@keyframes tb{{0%,{slot * .24:.3f}%{{transform:scaleX(0);animation-timing-function:steps(16)}}{slot * .46:.3f}%,100%{{transform:scaleX(1)}}}}"
        "@media (prefers-reduced-motion:reduce){.m0{opacity:1}}"
    )
    for i, pair in enumerate(cfg["lcd"]):
        delay = (i - n) * STEP if i else 0
        body = ""
        for row, line in enumerate(pair):
            assert len(line) <= 16, line
            body += (
                f'<clipPath id="c{i}{row}"><rect class="t{row + 1}" style="animation-delay:{delay}s;transform-origin:{px}px 0" x="{px}" y="{py + row * 9 * d - 1:.1f}" width="{full:.1f}" height="{8 * d:.1f}"/></clipPath>'
                f'<path clip-path="url(#c{i}{row})" d="{dots(line, px, py, d, row)}" fill="{INK}"/>'
            )
        out += f'<g class="m m{i}" style="animation-delay:{delay}s">{body}</g>'
    return out, css, gh + 44


def render(cfg, L):
    rect = (0, 0, L["w"], L["rows"]["hero"][1])
    label = f'{cfg["name"]}. {cfg["intro"]}'
    if L["mobile"]:
        out = f'<g transform="translate(372 21) scale(.5)">{usb()}</g>'
        out += text(cfg["name"], 26, 92, 54, SILK, "bold")
        t, y = block(cfg["intro"], 27, 121, 18.5, 380, SOFT)
        out += t
        lcd, css, h = _lcd(cfg, 25, y - 4, 3.18)
        return svg(L, rect, out + lcd, label, css)
    out = f'<g transform="translate(724 32)">{usb()}</g>'
    out += text(cfg["name"], 45, 101, 78, SILK, "bold")
    out += text(cfg["intro"], 48, 138, 21.5, SOFT)
    lcd, css, h = _lcd(cfg, 48, 164, 4.95)
    out += lcd
    out += f'<g transform="translate(736 262)">{mcu(cfg["chip_mark"])}</g>'
    out += f'<g transform="translate(668 156)">{led(GREEN)}</g>' + text("ON", 690, 162, 16, SILK, "bold")
    out += f'<g transform="translate(756 156)">{led("#ffc14d", True)}</g>' + text("L", 778, 162, 16, SILK, "bold")
    return svg(L, rect, out + hole(824, 50, 11), label, css)
