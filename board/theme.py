MASK = "#04555a"
EDGE = "#033f43"
COPPER = "#14878c"
GOLD = "#e6bb5c"
GOLD_DK = "#a87c2c"
SILK = "#f6f4ea"
SOFT = "#cfe3df"
BLACK = "#1a1d20"
BLACK_HI = "#30353a"
STEEL = "#c9ced1"
STEEL_DK = "#8b9297"
RED = "#ff5b45"
GREEN = "#7ee06b"
GLASS = "#bcd63a"
GLASS_DK = "#9db92a"
INK = "#1f2c08"
PAPER = "#eef0ea"

CSS = (
    "@keyframes run{from{stroke-dashoffset:1000}to{stroke-dashoffset:0}}"
    "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.12}}"
    ".p{stroke-dasharray:26 974;animation:run 5s linear infinite}"
    ".b{animation:blink 2s step-end infinite}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}.p{display:none}}"
)


def layout(mobile):
    """Slice rectangles (x, y, w, h) in one shared board coordinate system."""
    if mobile:
        w, heights = 430, dict(hero=304, feature=176, ai=226, app=226, hw1=196, hw2=204, tools=216, live=286, contact=130)
        split = 322.5
    else:
        w, heights = 860, dict(hero=346, feature=184, ai=190, app=190, hw1=150, hw2=150, tools=196, live=330, contact=122)
        split = 645
    rows, y = {}, 0
    for k, h in heights.items():
        rows[k] = (y, h)
        y += h
    return dict(mobile=mobile, w=w, h=y, split=split, rows=rows)
