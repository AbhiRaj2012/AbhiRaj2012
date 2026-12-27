from ..text import text
from ..theme import BLACK, BLACK_HI, GOLD, GREEN, RED, SILK, SOFT, STEEL


def legs(half, n, length=9, thick=5, sides="lrtb"):
    out, span = "", half * 2 - 14
    for i in range(n):
        o = -span / 2 + span * i / (n - 1) - thick / 2
        if "l" in sides:
            out += f'<rect x="{-half - length}" y="{o:.1f}" width="{length + 2}" height="{thick}" rx="1"/>'
        if "r" in sides:
            out += f'<rect x="{half - 2}" y="{o:.1f}" width="{length + 2}" height="{thick}" rx="1"/>'
        if "t" in sides:
            out += f'<rect y="{-half - length}" x="{o:.1f}" height="{length + 2}" width="{thick}" rx="1"/>'
        if "b" in sides:
            out += f'<rect y="{half - 2}" x="{o:.1f}" height="{length + 2}" width="{thick}" rx="1"/>'
    return f'<g fill="{STEEL}">{out}</g>'


def tenjin():
    waves = "".join(
        f'<path class="b" style="animation-delay:{i * .25}s" d="M{58 + i * 9} {-10 - i * 7}a{16 + i * 9} {16 + i * 9} 0 0 1 0 {20 + i * 14}" '
        f'fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round"/>' for i in range(2))
    return (
        legs(38, 7) + f'<rect x="-38" y="-38" width="76" height="76" rx="4" fill="{BLACK}"/>'
        f'<path d="M-38-34a4 4 0 0 1 4-4h68a4 4 0 0 1 4 4z" fill="{BLACK_HI}"/><circle cx="-29" cy="28" r="3.6" fill="{BLACK_HI}"/>'
        + text("天神", 0, 13, 32, SILK, "kanji", "middle") + waves
    )


def _soic(x, y, label, color, delay):
    pins = "".join(f'<rect x="{x - 34 + i * 17}" y="{y - 22}" width="6" height="44" rx="1"/>' for i in range(5))
    return (
        f'<g fill="{STEEL}">{pins}</g><rect x="{x - 40}" y="{y - 15}" width="80" height="30" rx="3" fill="{BLACK}"/>'
        + text(label, x - 32, y + 5.2, 15, SILK, "bold")
        + f'<circle class="b" style="animation-delay:{delay}s" cx="{x + 29}" cy="{y}" r="5" fill="{color}"/>'
    )


def judge():
    return (
        f'<path d="M-17-8v16M0-8v16M17-8v16" stroke="{GOLD}" stroke-width="3"/>'
        + _soic(0, -28, "reply", RED, 0) + _soic(0, 28, "judge", GREEN, 1)
    )


def mcu(mark, w=168, h=92):
    n, out = 12, ""
    for i in range(n):
        x = -w / 2 + 9 + i * (w - 26) / (n - 1)
        out += f'<rect x="{x:.1f}" y="{-h / 2 - 11}" width="8" height="{h + 22}" rx="1.5"/>'
    return (
        f'<g fill="{STEEL}">{out}</g><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{BLACK}"/>'
        f'<path d="M{-w / 2}-11a11 11 0 0 1 0 22z" fill="{BLACK_HI}"/><circle cx="{-w / 2 + 17}" cy="{h / 2 - 13}" r="4.4" fill="{BLACK_HI}"/>'
        + text(mark, 6, 7, 20, SOFT, "bold", "middle")
    )
