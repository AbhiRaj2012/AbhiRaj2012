"""Usage: python -m board.live.render LOGIN SNAKE_SVG OUT_DIR"""
import re
import sys
from pathlib import Path

from ..dotfont import dots
from .fetch import stats

INK = "#1f2c08"
SNAKE_COLORS = {"cb": "#0000", "cs": "#e6bb5c", "ce": "#033f43", "c0": "#033f43", "c1": "#4f8a3a", "c2": "#7fae3c", "c3": "#b2d040", "c4": "#eaf77c"}


def recolor(svg):
    """Return (css, shapes) of the snake svg, in board colours."""
    css = "".join(re.findall(r"<style>(.*?)</style>", svg, re.S))
    body = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$|<style>.*?</style>|<desc>.*?</desc>", "", svg, flags=re.S)
    if not css or not body:
        raise SystemExit("snake.svg has an unexpected format")
    root = ":root{" + ";".join(f"--{k}:{v}" for k, v in SNAKE_COLORS.items()) + "}"
    return re.sub(r":root\{[^}]*\}", "", css) + root, body


def screen(s, cols):
    cells = [("LAST 12 MONTHS", s["year"]), ("CURRENT STREAK", s["current"]), ("PUBLIC REPOS", s["repos"]), ("LONGEST STREAK", s["longest"])]
    line = lambda c, w: c[0] + str(c[1]).rjust(w - len(c[0]))
    if cols == 20:
        return [line(c, 20) for c in cells]
    return [line(cells[i], 18) + "    " + line(cells[i + 1], 18) for i in (0, 2)]


def fill(template, s, css, body):
    def lcd(m):
        cols, _, x, y, d = int(m[1]), m[2], float(m[3]), float(m[4]), float(m[5])
        return "".join(f'<path d="{dots(t, x, y, d, r)}" fill="{INK}"/>' for r, t in enumerate(screen(s, cols)))

    alt = f"{s['year']} contributions in the last 12 months, current streak {s['current']} days, longest streak {s['longest']} days, {s['repos']} public repositories."
    out = re.sub(r"@@LCD (\d+) (\d+) ([\d.]+) ([\d.]+) ([\d.]+)@@", lcd, template)
    return out.replace("@@CSS@@", css).replace("@@SNAKE@@", body).replace("@@ALT@@", alt)


def main(login, snake, out_dir, data=None):
    css, body = recolor(Path(snake).read_text())
    s, out = data or stats(login), Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for t in sorted((Path(__file__).parent / "templates").glob("live*.svg")):
        (out / t.name).write_text(fill(t.read_text(), s, css, body))
    print(s)


if __name__ == "__main__":
    main(*sys.argv[1:4])
