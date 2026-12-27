from . import devices, displays, chips

ART = {
    "tenjin": chips.tenjin,
    "gemmavigil": chips.judge,
    "scraper": devices.sd_card,
    "raho": displays.phone,
    "pdf": displays.epaper,
    "lock": devices.fingerprint,
    "thermo": devices.thermometer,
    "heart": displays.pulse,
    "calc": devices.keypad,
    "email": devices.envelope,
    "instagram": devices.camera,
    "tenjin-demo": devices.button,
}


def place(name, x, y, scale=1):
    return f'<g transform="translate({x:g} {y:g}) scale({scale:g})">{ART[name]()}</g>'
