from ..dotfont import grid
from ..theme import BLACK, BLACK_HI, GLASS, GOLD
from . import svg


def template(cfg, L):
    """Frame for the live panel. board/live/render.py fills the @@ markers."""
    y, h = L["rows"]["live"]
    if L["mobile"]:
        sx, sw, cols, rows, d, lx, ly = 22, 392, 20, 4, 2.86, 26, y + 108
    else:
        sx, sw, cols, rows, d, lx, ly = 32, 800, 40, 2, 2.95, 48, y + 198
    gw, gh = cols * 6 * d + 22, (rows * 9 - 2) * d + 22
    gx, gy = lx + 12, ly + 12
    px, py = gx + 11 + d / 2, gy + 11
    out = (
        f'<svg x="{sx}" y="{y + 10}" width="{sw}" height="{sw * 192 / 880:.1f}" viewBox="-16 -32 880 192">@@SNAKE@@</svg>'
        f'<rect x="{lx}" y="{ly}" width="{gw + 24:.1f}" height="{gh + 24:.1f}" rx="6" fill="{BLACK}"/><rect x="{gx - 5}" y="{gy - 5}" width="{gw + 10:.1f}" height="{gh + 10:.1f}" rx="4" fill="{BLACK_HI}"/>'
        f'<rect x="{gx}" y="{gy}" width="{gw:.1f}" height="{gh:.1f}" rx="2" fill="{GLASS}"/>{grid(cols, rows, px, py, d, "off")}@@LCD {cols} {rows} {px:.3f} {py:.3f} {d}@@'
    )
    return svg(L, (0, y, L["w"], h), out, "@@ALT@@", "@@CSS@@")
