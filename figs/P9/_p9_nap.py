"""Shared by the figures of Chapter 8 of P9: the molecule of 2-naphthol, clouds, squares with four corners, a scale of volts with the negative values above.

The dark molecule is grey, a star says that it is excited. The acid is blue and the base is green. A straight arrow up is light, a sideways arrow is a proton or an electron on its way.
"""

from _p9_jab import (
    BACK,
    BAD,
    DONE,
    FILL,
    FINE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    STAR,
    Plot,
    ball,
    bold,
    card,
    dot,
    figure,
    heat,
    light,
    math,
    np,
    page,
    power,
    ring,
    rows,
    star,
    state,
    tint,
    words,
)
from _p9_mea import K, hue, number, wavy

ACID, BASE, ELECTRON = GLOW, DONE, "#B45309"
UNIT = 5.70804                           # RT ln 10 at 298.15 K, kJ/mol
F = 96.4853321                           # kJ/(mol V)
E = "$E^\\circ$"
W = 2.54 * FULL                          # the width of a page in centimetres


def signed(v, digits=2):
    """A potential with its sign."""
    s = f"{abs(v):.{digits}f}"
    return ("$-$" if v < 0 else "+") + s


def naphthol(c, x, y, s=0.62, color=INK, width=1.5, proton=True, minus=False, size=None):
    """2-Naphthol with the middle of its shared bond at (x, y) and the bond length s. Gives the places of the oxygen and of the proton."""
    h = s * math.cos(math.pi / 6)
    r = [(x + h + s * math.cos(math.radians(30 + 60 * k)), y + s * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    q = [(2 * x - u, v) for u, v in r]
    for p, m, inner in ((r, x + h, ((0, 1), (2, 3), (4, 5))), (q, x - h, ((0, 1), (4, 5)))):
        c.path(p, closed=True, color=color, width=width)
        for a, b in inner:
            t = [(m + 0.76 * (p[k][0] - m), y + 0.76 * (p[k][1] - y)) for k in (a, b)]
            c.segment(t[0], t[1], color=color, width=0.8 * width)
    o = (r[0][0] + h, r[0][1] + s / 2)
    c.segment(r[0], (r[0][0] + 0.7 * h, r[0][1] + 0.35 * s), color=color, width=width)
    more = {} if size is None else {"size": size}
    words(c, o[0], o[1], "O$^-$" if minus else "O", color=color, **more)
    n = (o[0] + 1.05 * s, o[1])
    if proton:
        c.segment((o[0] + 0.3 * s, o[1]), (o[0] + 0.75 * s, o[1]), color=color, width=width)
        words(c, n[0], n[1], "H", color=color, **more)
    return o, n


def cloud(c, patches, color, layer=BACK):
    """Soft patches (x, y, r, k): three circles inside one another, all the wide ones first, so that neighbours run into each other."""
    t = np.linspace(0, 2 * math.pi, 61)[:-1]
    for j, f in enumerate((1.0, 0.74, 0.48)):
        for x, y, r, k in patches:
            c.polygon([(x + f * r * math.cos(u), y + f * r * math.sin(u)) for u in t], fill=tint(color, k - 0.16 * j), color=None, layer=layer)


def hydronium(c, x, y, r=0.3, color=BASE):
    """The proton on the water."""
    c.circle((x, y), r, fill=tint(color, 0.8), color=color, width=1.0)
    words(c, x, y, "H$^+$", color=color, size=FINE)


def corner(c, x, y, name, excited=False, w=1.5, h=0.72, color=INK, note=None):
    """A substance on a corner of a square."""
    card(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, color=STAR if excited else color, fill=tint(STAR, 0.86) if excited else "white", width=1.3 if excited else 1.0)
    words(c, x, y, bold(name))
    if excited:
        star(c, x + w / 2 - 0.02, y + h / 2 - 0.02, 0.17)
    if note:
        words(c, x, y - h / 2 - 0.27, note, size=FINE, color=GREY)


def cycle(c, frame, names, sides, moves=("$-$ H$^+$", "$-$ H$^+$"), color=BASE, wide=1.5, missing=BAD, lift=(0, 0)):
    """The square with the corners names = (bottom left, bottom right, top left, top right) and the texts sides = (left, right, bottom, top).
    lift raises the two corners on the right, at the bottom and at the top."""
    x0, y0, x1, y1 = frame
    at = ((x0, y0), (x1, y0 + lift[0]), (x0, y1), (x1, y1 + lift[1]))
    for k, (p, name) in enumerate(zip(at, names, strict=True)):
        corner(c, *p, name, excited=k > 1, w=wide)

    def ink(s, usual):
        return missing if s.strip() == "?" else usual

    def show(x, y, s, usual, pos):
        words(c, x, y, bold(s) if s.strip() == "?" else s, pos=pos, color=ink(s, usual), **({"size": "Large"} if s.strip() == "?" else {}))

    left, right, bottom, top = sides
    light(c, (x0, y0 + 0.42), (x0, y1 - 0.42), color=LIGHT)
    light(c, (x1, y0 + lift[0] + 0.42), (x1, y1 + lift[1] - 0.42), color=LIGHT)
    show(x0 - 0.18, (y0 + y1) / 2, left, LIGHT, "left")
    show(x1 + 0.18, (y0 + y1) / 2 + sum(lift) / 2, right, LIGHT, "right")
    for (p, q), s, m, side in (((at[0], at[1]), bottom, moves[0], 1), ((at[2], at[3]), top, moves[1], 1)):
        up = 0.05 if q[1] > p[1] else 0.0
        c.arrow((p[0] + wide / 2 + 0.1, p[1] + up), (q[0] - wide / 2 - 0.12, q[1] - up), color=color, width=1.8)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        show(mid[0], mid[1] + 0.36, s, color, "center")
        if m:
            words(c, mid[0], mid[1] - 0.36, m, color=GREY)
    return at


class Volts:
    """An upright scale of volts with the negative values above."""

    def __init__(self, c, x, y0, y1, low, high):
        self.c, self.x, self.y0, self.y1, self.low, self.high = c, x, y0, y1, low, high

    def y(self, v):
        """low is the most negative value, at the top y1; high stands at y0."""
        return self.y1 - (v - self.low) / (self.high - self.low) * (self.y1 - self.y0)

    def axis(self, ticks, digits=1, title=E + ", V"):
        self.c.segment((self.x, self.y0), (self.x, self.y1), color="ink", width=0.8)
        for v in ticks:
            self.c.segment((self.x - 0.09, self.y(v)), (self.x, self.y(v)), color="ink", width=0.6)
            words(self.c, self.x - 0.16, self.y(v), "0" if v == 0 else signed(v, digits), pos="left", size=FINE)
        words(self.c, self.x - 0.7, self.y1 + 0.42, title, pos="right")

    def level(self, v, a, b, color=INK, width=2.4, excited=False):
        self.c.segment((a, self.y(v)), (b, self.y(v)), color=color, width=width)
        if excited:
            star(self.c, a - 0.0, self.y(v) + 0.2, 0.15)


__all__ = [
    "ACID",
    "BACK",
    "BAD",
    "BASE",
    "DONE",
    "ELECTRON",
    "FILL",
    "FINE",
    "FULL",
    "GLOW",
    "GREY",
    "HEAT",
    "INK",
    "LIGHT",
    "PALE",
    "STAR",
    "UNIT",
    "E",
    "F",
    "K",
    "Plot",
    "Volts",
    "W",
    "ball",
    "bold",
    "card",
    "cloud",
    "corner",
    "cycle",
    "dot",
    "figure",
    "heat",
    "hue",
    "hydronium",
    "light",
    "math",
    "naphthol",
    "np",
    "number",
    "page",
    "power",
    "ring",
    "rows",
    "signed",
    "star",
    "state",
    "tint",
    "wavy",
    "words",
]
