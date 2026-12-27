from ..parts import place
from ..text import text
from ..theme import BLACK, BLACK_HI, GOLD, SILK, SOFT
from . import svg


def tools(cfg, L):
    y, h = L["rows"]["tools"]
    names, out = cfg["tools"], ""
    if L["mobile"]:
        out += text("Tools I use", 28, y + 40, 21, SILK, "bold")
        for i, n in enumerate(names):
            c, r = i // 5, i % 5
            px, py = (34, 150, 300)[c], y + 72 + r * 29
            out += f'<circle cx="{px}" cy="{py}" r="6" fill="{GOLD}"/><circle cx="{px}" cy="{py}" r="2.6" fill="#032f32"/>' + text(n, px + 13, py + 5.4, 15.5, SOFT)
    else:
        n = len(names)
        x0, pitch, top = 74, 50.14, y + 138
        out += f'<rect x="{x0 - 26}" y="{top}" width="{pitch * (n - 1) + 52}" height="36" rx="3" fill="{BLACK}"/>'
        for i, name in enumerate(names):
            px = x0 + i * pitch
            out += f'<rect x="{px - 9}" y="{top + 9}" width="18" height="18" rx="2" fill="{BLACK_HI}"/><rect x="{px - 4.5}" y="{top + 13.5}" width="9" height="9" fill="{GOLD}"/>'
            out += f'<g transform="rotate(-45 {px} {top - 12})">' + text(name, px, top - 7, 17.5, SILK) + "</g>"
    return svg(L, (0, y, L["w"], h), out, "Tools I use: " + ", ".join(names) + ".")


def contact(cfg, L, i):
    people = cfg["contacts"]
    c, (y, h) = people[i], L["rows"]["contact"]
    w = L["w"] / len(people)
    x = w * i
    narrow = L["mobile"]
    cy = y + (h - 34) / 2 + 2
    out = place(c["id"], x + (50 if narrow else 84), cy, .72 if narrow else 1)
    tx = x + (82 if narrow else 134)
    out += text(c["title"], tx, cy + (6 if narrow else -3), 19 if narrow else 23, SILK, "bold")
    if not narrow and len(people) < 3:
        out += text(c["text"], tx, cy + 20, 16.8, SOFT)
    pitch, fw = (17.2, 11) if narrow else (21.5, 14)
    count = int((L["w"] - 60) // pitch)
    fx = (L["w"] - (count - 1) * pitch - fw) / 2
    for _ in range(count):
        if fx + fw > x and fx < x + w:
            out += f'<path d="M{fx:g} {y + h}v-24a3 3 0 0 1 3-3h{fw - 6}a3 3 0 0 1 3 3v24z" fill="{GOLD}"/>'
        fx += pitch
    return svg(L, (x, y, w, h), out, f'{c["title"]}: {c["text"]}')
