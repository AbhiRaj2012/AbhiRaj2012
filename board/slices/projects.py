from ..parts import place
from ..text import block, text, wrap
from ..theme import GOLD, SILK, SOFT
from . import svg


def _alt(p):
    return ". ".join(s.rstrip(".") for s in (p["title"], p.get("text", ""), p.get("stack", "")) if s) + "."


def _label(p, x, cy, limit, ts, bs):
    """Title, text and stack, vertically centred on cy."""
    lines = len(wrap(p["title"], ts, limit, "bold")) * ts * 1.12 + len(wrap(p["text"], bs, limit)) * bs * 1.32
    if p.get("stack"):
        lines += bs * 1.5
    y = cy - lines / 2 + ts * .82
    a, y = block(p["title"], x, y, ts, limit, SILK, "bold", 1.12)
    b, y = block(p["text"], x, y + bs * .12, bs, limit, SOFT)
    c = text(p["stack"], x, y + bs * .22, bs * .94, GOLD) if p.get("stack") else ""
    return a + b + c


def feature(cfg, L):
    p, (y, h) = cfg["feature"], L["rows"]["feature"]
    rect = (0, y, L["split"], h)
    if L["mobile"]:
        out = place("tenjin", 72, y + h / 2, .78) + _label({**p, "stack": ""}, 138, y + h / 2, 178, 25, 15.5)
    else:
        out = place("tenjin", 116, y + h / 2, 1.2) + _label(p, 228, y + h / 2, 400, 33, 18)
    return svg(L, rect, out, _alt(p))


def demo(cfg, L):
    p, (y, h) = cfg["feature"]["button"], L["rows"]["feature"]
    rect = (L["split"], y, L["w"] - L["split"], h)
    cx, s, ts = (382, .8, 16.5) if L["mobile"] else (760, 1.12, 21)
    out = place("tenjin-demo", cx, y + h / 2 - 12, s) + text(p["title"], cx, y + h / 2 + (46 if L["mobile"] else 62), ts, SILK, "bold", "middle")
    return svg(L, rect, out, f'{p["title"]}: {cfg["feature"]["title"]}')


def tile(p, L, row, col):
    y, h = L["rows"][row]
    half = L["w"] / 2
    x0 = half * col
    big = row in ("ai", "app")
    if L["mobile"]:
        lx = x0 + (28 if col == 0 else 22)
        out = place(p["id"], lx + 42, y + 62, .8)
        a, ty = block(p["title"], lx, y + 132, 19, 182, SILK, "bold", 1.12)
        b, ty = block(p["text"], lx, ty + 1, 14.5, 180, SOFT, lead=1.26)
        out += a + b
    else:
        out = place(p["id"], x0 + 108, y + h / 2, 1.08 if big else .96)
        out += _label(p, x0 + 178, y + h / 2, 238, 23.5, 16.8)
    return svg(L, (x0, y, half, h), out, _alt(p))
