from ..theme import BLACK, BLACK_HI, GOLD, GREEN, INK, PAPER, SILK, STEEL


def phone():
    return (
        f'<rect x="-28" y="-50" width="56" height="100" rx="8" fill="{BLACK}"/><rect x="-23" y="-41" width="46" height="80" rx="2" fill="#f0b95a"/>'
        f'<path d="M-23 14h46v25h-46z" fill="#2f6f8f"/><path d="M-15 14v-22L0-22 15-8v22z" fill="{SILK}"/>'
        f'<path d="M-19-6L0-24 19-6" fill="none" stroke="#c2513b" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
        f'<rect x="-5" y="-1" width="10" height="15" fill="#2f6f8f"/><circle cx="2" cy="7" r="1.3" fill="{SILK}"/>'
        f'<rect x="-15" y="21" width="30" height="4" rx="2" fill="{SILK}"/><rect x="-15" y="29" width="19" height="4" rx="2" fill="{SILK}" fill-opacity=".6"/>'
        f'<rect x="-7" y="43" width="14" height="3" rx="1.5" fill="{BLACK_HI}"/>'
    )


def _page(ink):
    rows = [(-28, 34), (-14, 50), (-5, 50), (4, 42), (18, 50), (27, 30)]
    return "".join(f'<rect x="-25" y="{y}" width="{w}" height="{6 if y == -28 else 4}" rx="1" fill="{ink}"/>' for y, w in rows)


def epaper():
    return (
        f'<rect x="-42" y="-50" width="84" height="100" rx="4" fill="{SILK}"/><rect x="-35" y="-43" width="70" height="82" fill="{PAPER}"/>{_page(BLACK)}'
        f'<clipPath id="inv"><path d="M35-43v82h-70z"/></clipPath><g clip-path="url(#inv)"><rect x="-35" y="-43" width="70" height="82" fill="{BLACK}"/>{_page(PAPER)}</g>'
        f'<path d="M-24 45h48" stroke="{GOLD}" stroke-width="4" stroke-dasharray="4 3.3"/>'
    )


def pulse():
    trace = "M-38 6h14l5-9 6 9h5l6-32 8 48 6-16h26"
    return (
        f'<rect x="-50" y="-38" width="100" height="76" rx="5" fill="{BLACK}"/><rect x="-42" y="-28" width="84" height="52" rx="2" fill="#0a1512"/>'
        f'<path d="{trace}" fill="none" stroke="{GREEN}" stroke-opacity=".28" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="{trace}" pathLength="1000" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linejoin="round" stroke-dasharray="420 580" style="animation:run 1.8s linear infinite"/>'
        f'<path d="M-24 31h48" stroke="{GOLD}" stroke-width="5" stroke-dasharray="5 9.3"/>'
    )
