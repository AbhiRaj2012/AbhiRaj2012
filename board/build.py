"""Redraws every static slice and README.md from config.json.

pip install fonttools brotli uharfbuzz
python -m board.build
"""
import json
from html import escape
from pathlib import Path

from .slices import edge, hero, live, projects
from .theme import layout

ROOT = Path(__file__).parent.parent
ASSETS = ROOT / "assets" / "board"
NARROW = "(max-width: 1000px)"


def picture(src, alt, share, url=None):
    small = src.replace(".svg", "-m.svg")
    img = f'<picture><source media="{NARROW}" srcset="{small}"><img src="{src}" width="{share}%" align="top" alt="{escape(alt)}"></picture>'
    return f'<a href="{escape(url)}">{img}</a>' if url else img


def slices(cfg, L):
    f = cfg["feature"]
    yield "hero", hero.render(cfg, L)
    yield f["id"], projects.feature(cfg, L)
    yield f["button"]["id"], projects.demo(cfg, L)
    for kind, rows in (("projects", ("ai", "app")), ("hardware", ("hw1", "hw2"))):
        for i, p in enumerate(cfg[kind]):
            yield p["id"], projects.tile(p, L, rows[i // 2], i % 2)
    yield "tools", edge.tools(cfg, L)
    for i, c in enumerate(cfg["contacts"]):
        yield c["id"], edge.contact(cfg, L, i)


def readme(cfg):
    f, b = cfg["feature"], cfg["feature"]["button"]
    base = f"https://raw.githubusercontent.com/{cfg['user']}/{cfg['user']}"
    at = lambda i: f"{base}/main/assets/board/{i}.svg"
    say = lambda p: " ".join(filter(None, (p["title"] + ".", p.get("text"), p.get("stack"))))
    rows = [
        picture(at("hero"), f'{cfg["name"]}. {cfg["intro"]}', 100),
        picture(at(f["id"]), say(f), 75, f["url"]) + picture(at(b["id"]), f'{b["title"]}: {f["title"]}', 25, b["url"]),
    ]
    for group in (cfg["projects"], cfg["hardware"]):
        for i in range(0, len(group), 2):
            rows.append("".join(picture(at(p["id"]), say(p), 50, p["url"]) for p in group[i:i + 2]))
    rows.append(picture(at("tools"), "Tools I use: " + ", ".join(cfg["tools"]), 100))
    rows.append(picture(f"{base}/output/live.svg", "A snake eating my contribution graph, with my contribution and streak counts below it", 100))
    share = f"{100 / len(cfg['contacts']):.4g}"
    rows.append("".join(picture(at(c["id"]), f'{c["title"]}: {c["text"]}', share, c["url"]) for c in cfg["contacts"]))
    games = [f"[{n}]({u})" for n, u in cfg["early_games"]]
    return "<p>\n" + "\n".join(rows) + "\n</p>\n\n" + f"A few small games I made along the way: {', '.join(games[:-1])} and {games[-1]}.\n"


def main():
    cfg = json.loads((Path(__file__).parent / "config.json").read_text(encoding="utf-8"))
    ASSETS.mkdir(parents=True, exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    for mobile, tail in ((False, ""), (True, "-m")):
        L = layout(mobile)
        for name, body in slices(cfg, L):
            (ASSETS / f"{name}{tail}.svg").write_text(body, encoding="utf-8")
        (Path(__file__).parent / "live" / "templates" / f"live{tail}.svg").write_text(live.template(cfg, L), encoding="utf-8")
    (ROOT / "README.md").write_text(readme(cfg), encoding="utf-8")


if __name__ == "__main__":
    main()
