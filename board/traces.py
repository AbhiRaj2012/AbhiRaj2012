from .theme import COPPER, GOLD, MASK, SILK


def _d(pts):
    return "M" + "L".join(f"{x:g} {y:g}" for x, y in pts)


def _peel(x, y0, cy, to):
    return [(x, y0), (x, cy - 14), (x + 14, cy), (to, cy)]


def routes(L):
    """Every copper trace on the board as (points, carries_pulse)."""
    R, out = L["rows"], []
    mid = lambda k: R[k][0] + R[k][1] / 2
    left = ["feature", "ai", "app", "hw1", "hw2"]
    right = ["ai", "app", "hw1", "hw2"]
    end = R["contact"][0] + R["contact"][1] - 40
    if L["mobile"]:
        top = R["hero"][1] - 34
        art = lambda k: R[k][0] + 62
        out.append(([(44, top), (44, top + 6), (9, top + 41), (9, end)], True))
        out.append(([(56, top), (56, top + 2), (15, top + 43), (15, art("hw2") - 14), (29, art("hw2")), (60, art("hw2"))], True))
        for k in left[1:-1]:
            out.append((_peel(15, art(k) - 20, art(k), 60), False))
        fy = R["ai"][0] - 6
        out.append(([(300, top), (300, top + 24), (327, top + 51), (327, mid("feature") - 14), (341, mid("feature")), (370, mid("feature"))], True))
        out.append(([(327, mid("feature") - 20), (327, fy - 10), (317, fy), (234, fy), (222, fy + 12), (222, art("hw2") - 14), (236, art("hw2")), (280, art("hw2"))], True))
        for k in right[:-1]:
            out.append((_peel(222, art(k) - 20, art(k), 280), False))
        return out
    top = R["hero"][1] - 30
    for i in range(6):
        sx, tx, y = 66 + 10 * i, 10 + 6 * i, top + 4
        pts = [(sx, top), (sx, y), (tx, y + sx - tx)]
        if i == 0:
            pts += [(tx, end)]
        else:
            cy = mid(left[5 - i])
            pts += _peel(tx, y + sx - tx, cy, 80)[1:]
        out.append((pts, i in (0, 1, 3, 5)))
    seam = R["ai"][0]
    for i in range(5):
        sx, x1, y = 700 + 14 * i, 652 + 6 * i, top + 4
        pts = [(sx, top), (sx, y), (x1, y + sx - x1)]
        if i == 4:
            pts += _peel(x1, 0, mid("feature"), 720)[1:]
        else:
            x2, sy = 438 + 6 * i, seam - 9 + 6 * i
            cy = mid(right[3 - i])
            pts += [(x1, sy - 8), (x1 - 8, sy), (x2 + 8, sy), (x2, sy + 8)] + _peel(x2, 0, cy, 505)[1:]
        out.append((pts, i in (0, 2, 4)))
    return out


def draw(L, rect):
    x, y, w, h = rect
    out = ""
    for pts, pulse in routes(L):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        if max(xs) < x - 4 or min(xs) > x + w + 4 or max(ys) < y - 4 or min(ys) > y + h + 4:
            continue
        d = _d(pts)
        out += f'<path d="{d}" fill="none" stroke="{COPPER}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
        if pulse:
            out += f'<path class="p" d="{d}" pathLength="1000" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
    return out


def via(x, y, r=4.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="{r * .45:.1f}" fill="{MASK}"/>'


def hole(x, y, r=13):
    return (
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="{r * .62:.1f}" fill="#032f32"/>'
        f'<circle cx="{x}" cy="{y}" r="{r + 4}" fill="none" stroke="{SILK}" stroke-opacity=".55" stroke-width="1.4"/>'
    )
