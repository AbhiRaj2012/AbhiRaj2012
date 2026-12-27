from ..text import text
from ..theme import BLACK, BLACK_HI, EDGE, GOLD, GOLD_DK, MASK, RED, SILK, STEEL, STEEL_DK


def sd_card():
    pins = "".join(f'<rect x="{-24 + i * 9.4:.1f}" y="-44" width="6" height="15" rx="1"/>' for i in range(6))
    return (
        f'<rect x="-46" y="4" width="92" height="46" rx="3" fill="{STEEL}"/><path d="M-46 20h92" stroke="{STEEL_DK}" stroke-width="2"/>'
        f'<path d="M-32-46a4 4 0 0 1 4-4h48l14 14v60h-66z" fill="{BLACK}"/><g fill="{GOLD}">{pins}</g>'
        f'<rect x="-25" y="-21" width="52" height="24" rx="2" fill="{SILK}"/>' + text("CSV", 1, -3, 18, BLACK, "bold", "middle")
        + f'<path d="M-46 14h92v32a4 4 0 0 1-4 4h-84a4 4 0 0 1-4-4z" fill="{STEEL}"/><circle cx="-36" cy="41" r="3" fill="{STEEL_DK}"/><circle cx="36" cy="41" r="3" fill="{STEEL_DK}"/>'
    )


def fingerprint():
    ridges = (
        "M-19 13c-4-9-5-18-1-26M-13-20C-2-31 16-27 21-13c2 7 2 14 1 21M-12 20c-5-11-7-21-3-29C-10-19 6-19 12-9c4 8 3 18 1 28"
        "M-3 24C-9 12-11 3-8-3-5-10 4-9 6-2c3 9 2 18 0 27M-1 1c1 9 2 16 1 25"
    )
    return (
        f'<rect x="-46" y="-46" width="92" height="92" rx="10" fill="{BLACK}"/><circle r="38" fill="{BLACK_HI}"/><circle r="38" fill="none" stroke="{GOLD}" stroke-width="3.4"/>'
        f'<path d="{ridges}" fill="none" stroke="{SILK}" stroke-width="3.2" stroke-linecap="round"/>'
        f'<rect x="-30" y="-1.5" width="60" height="3" rx="1.5" fill="{RED}"><animateTransform attributeName="transform" type="translate" values="0-20;0 22;0-20" dur="3.6s" repeatCount="indefinite"/></rect>'
    )


def thermometer():
    return (
        f'<path d="M22-30l14-14 8 8-14 14z" fill="{STEEL_DK}"/><circle r="42" fill="{STEEL_DK}"/><circle r="38" fill="{STEEL}"/><circle r="27" fill="#e4e7e8"/>'
        f'<circle r="16" fill="{BLACK}"/><path d="M-9-6a11 11 0 0 1 10-5" fill="none" stroke="{STEEL}" stroke-width="3" stroke-linecap="round"/>'
        f'<circle r="21" fill="none" stroke="{RED}" stroke-width="2.6"><animate attributeName="r" values="17;46" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="1;0" dur="2.4s" repeatCount="indefinite"/></circle>'
    )


def keypad():
    keys = ["789+", "456-", "123x", "C0=/"]
    out = f'<rect x="-46" y="-46" width="92" height="92" rx="6" fill="{BLACK}"/>'
    for r, line in enumerate(keys):
        for c, k in enumerate(line):
            x, y = -31.5 + c * 21, -31.5 + r * 21
            hot = k in "+-x/="
            out += f'<rect x="{x - 8.5}" y="{y - 8.5}" width="17" height="17" rx="3" fill="{GOLD if hot else SILK}"/>'
            out += text(k, x, y + 5, 14, BLACK, "bold", "middle")
    return out


def button():
    return (
        f'<g fill="{STEEL}"><rect x="-47" y="-28" width="94" height="8"/><rect x="-47" y="20" width="94" height="8"/></g>'
        f'<rect x="-38" y="-38" width="76" height="76" rx="6" fill="{BLACK_HI}"/><g fill="{BLACK}"><circle cx="-30" cy="-30" r="3.4"/><circle cx="30" cy="-30" r="3.4"/><circle cx="-30" cy="30" r="3.4"/><circle cx="30" cy="30" r="3.4"/></g>'
        f'<circle r="28" fill="#a92f1f"/><circle cy="-3" r="26" fill="{RED}"/><path d="M-7-14L12-3-7 8z" fill="{SILK}"/>'
    )


def envelope():
    return (
        f'<rect x="-32" y="-22" width="64" height="44" rx="4" fill="{GOLD}"/><path d="M-30-19L0 5 30-19" fill="none" stroke="{MASK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def camera():
    return (
        f'<rect x="-26" y="-26" width="52" height="52" rx="15" fill="{GOLD}"/><rect x="-18.5" y="-18.5" width="37" height="37" rx="9" fill="none" stroke="{MASK}" stroke-width="3.6"/>'
        f'<circle r="8.6" fill="none" stroke="{MASK}" stroke-width="3.6"/><circle cx="11.4" cy="-11.4" r="2.5" fill="{MASK}"/>'
    )


def usb():
    return (
        f'<rect x="-44" y="-30" width="88" height="70" rx="4" fill="{STEEL}"/><path d="M-44-22h88" stroke="{STEEL_DK}" stroke-width="2"/>'
        f'<g fill="{STEEL_DK}"><rect x="-28" y="-8" width="16" height="22" rx="2"/><rect x="12" y="-8" width="16" height="22" rx="2"/></g><path d="M-44 34h88v6h-88z" fill="{EDGE}" fill-opacity=".35"/>'
    )


def led(color, blink=False):
    cls = ' class="b"' if blink else ""
    return (
        f'<rect x="-11" y="-6" width="22" height="12" rx="2" fill="{SILK}"/><path d="M-11-6h5V6h-5zM6-6h5V6H6z" fill="{GOLD_DK}"/>'
        f'<g{cls}><circle r="13" fill="{color}" fill-opacity=".28"/><circle r="5" fill="{color}"/></g>'
    )
