from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(__file__).parent / "fonts"


class Face:
    def __init__(self, name):
        import io
        tt = TTFont(FONTS / f"{name}.woff2")
        tt.flavor = None
        buf = io.BytesIO()
        tt.save(buf)
        self.tt = TTFont(io.BytesIO(buf.getvalue()))
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upm = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(buf.getvalue()))

    def shape(self, s):
        b = hb.Buffer()
        b.add_str(s)
        b.guess_segment_properties()
        hb.shape(self.hb, b, {"kern": True})
        return [(self.order[i.codepoint], p.x_advance, p.x_offset) for i, p in zip(b.glyph_infos, b.glyph_positions)]

    def width(self, s, size):
        return sum(a for _, a, _ in self.shape(s)) * size / self.upm

    def path(self, s, x, y, size):
        k, pen = size / self.upm, SVGPathPen(self.glyphs, ntos=lambda v: f"{round(v, 1):g}")
        for name, adv, off in self.shape(s):
            self.glyphs[name].draw(TransformPen(pen, (k, 0, 0, -k, x + off * k, y)))
            x += adv * k
        return pen.getCommands()


FACES = {n: Face(n) for n in ("medium", "bold", "kanji")}


def width(s, size, face="medium"):
    return FACES[face].width(s, size)


def text(s, x, y, size, fill, face="medium", anchor="start", extra=""):
    if anchor != "start":
        w = width(s, size, face)
        x -= w / 2 if anchor == "middle" else w
    return f'<path d="{FACES[face].path(s, x, y, size)}" fill="{fill}"{extra}/>'


def wrap(s, size, limit, face="medium"):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and width(trial, size, face) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def block(s, x, y, size, limit, fill, face="medium", lead=1.32):
    """Wrapped text. Returns (svg, y of the next baseline)."""
    out = ""
    for line in wrap(s, size, limit, face):
        out += text(line, x, y, size, fill, face)
        y += size * lead
    return out, y
