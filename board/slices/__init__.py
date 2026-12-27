from ..theme import CSS, EDGE, MASK
from ..traces import draw


def svg(L, rect, body, label, css=""):
    x, y, w, h = rect
    r, H, W = 24, L["h"], L["w"]
    board = f'<path d="M0 {14 + r}a{r} {r} 0 0 1 {r}-{r}h{W - 2 * r}a{r} {r} 0 0 1 {r} {r}V{H - r}a{r} {r} 0 0 1-{r} {r}h-{W - 2 * r}a{r} {r} 0 0 1-{r}-{r}z" fill="{MASK}"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:g} {y:g} {w:g} {h:g}" width="{w:g}" height="{h:g}" preserveAspectRatio="none" role="img" aria-label="{label}">'
        f"<style>{CSS}{css}</style>{board}{draw(L, rect)}{body}</svg>"
    )
