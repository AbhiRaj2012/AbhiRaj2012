_ROWS = """
A 0E1111111F1111|B 1E11111E11111E|C 0E11101010110E|D 1C12111111121C|E 1F10101E10101F|F 1F10101E101010
G 0E11101711110F|H 1111111F111111|I 0E04040404040E|J 0702020202120C|K 11121418141211|L 1010101010101F
M 111B1515111111|N 11111915131111|O 0E11111111110E|P 1E11111E101010|Q 0E11111115120D|R 1E11111E141211
S 0F10100E01011E|T 1F040404040404|U 1111111111110E|V 11111111110A04|W 1111111515150A|X 11110A040A1111
Y 1111110A040404|Z 1F01020408101F|0 0E11131519110E|1 040C040404040E|2 0E11010204081F|3 1F02040201110E
4 02060A121F0202|5 1F101E0101110E|6 0608101E11110E|7 1F010204080808|8 0E11110E11110E|9 0E11110F01020C
, 000000000C0408|! 04040404000004|' 0C040800000000|. 00000000000C0C|: 000C0C000C0C00|- 0000001F000000
"""
GLYPHS = {
    e.split(" ")[0]: [int(e.split(" ")[1][i:i + 2], 16) for i in range(0, 14, 2)]
    for line in _ROWS.strip().splitlines() for e in line.split("|")
}


def dots(text, x, y, d, row=0):
    """Path data for text on a character LCD whose dot pitch is d."""
    s, out = round(d * 0.88, 2), []
    for col, ch in enumerate(text.upper()):
        for r, bits in enumerate(GLYPHS.get(ch, [0] * 7)):
            for c in range(5):
                if bits >> (4 - c) & 1:
                    px = round(x + (col * 6 + c) * d, 2)
                    py = round(y + (row * 9 + r) * d, 2)
                    out.append(f"M{px:g} {py:g}h{s:g}v{s:g}h-{s:g}z")
    return "".join(out)


def grid(cols, rows, x, y, d, ident):
    """The faint unlit dots, one repeated pattern cell per character."""
    s = round(d * 0.88, 2)
    cell = "".join(f"M{c * d:.2f} {r * d:.2f}h{s}v{s}h-{s}z" for r in range(7) for c in range(5))
    return (
        f'<pattern id="{ident}" x="{x}" y="{y}" width="{6 * d:.3f}" height="{9 * d:.3f}" patternUnits="userSpaceOnUse">'
        f'<path d="{cell}" fill="#000" fill-opacity=".07"/></pattern>'
        f'<rect x="{x}" y="{y}" width="{cols * 6 * d:.2f}" height="{(rows * 9 - 2) * d:.2f}" fill="url(#{ident})"/>'
    )
