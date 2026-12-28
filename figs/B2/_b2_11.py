"""Shared by the figures of B2, Chapter 11: the wheel in its wall from the side and from above, the head with its pockets, and the numbers.

    page(c, FULL, H)
    wall(c, 0.3, 13.2, 3.4, 4.6)                   # outside is above, inside is below, as in Chapter 10
    wheel(c, 6.0, 4.0, 1.0)                        # the head hangs into the inside; what turns is strong, what stands is pale
    small(c, 3.0, 4.0, turn=180, s=0.5)            # the same as a sign, with its head in the direction turn
    ring(c, 5, 4, 1.6, 8, load=range(7))           # from above, that is from outside
    head(c, 5, 4, 1.6, lean=90)                    # from above; the shaft leans on the open pocket
"""

import math

from _b2 import PHOSPHATE, adp, atp, phosphate
from _b2_10 import (
    BODY,
    CARBON,
    ELECTRON,
    GIBBS,
    GREY,
    LABEL,
    OXYGEN,
    PRICE,
    PROTON,
    RIGHT,
    SMALL,
    WATER,
    WRONG,
    F,
    Map,
    Plot,
    bend,
    card,
    cross,
    electron,
    hook,
    lines,
    machine,
    mitochondrion,
    note,
    np,
    oval,
    page,
    person,
    proton,
    rect,
    say,
    tint,
    tray,
    two,
    wall,
    water,
)
from _b2_numbers import BODY as WARM
from _b2_numbers import R, per_atp, tenfold, yield_of_glucose

TURN = "#0F766E"                                   # what turns
STAND = tint(BODY, 0.8)                            # what stands
COST = 50.0                                        # kJ for a mole of ATP in a cell, as the text takes it
MV37, MV25 = 1000 * tenfold(WARM) / F, 1000 * tenfold() / F     # mV for one unit of pH
assert (round(MV37, 1), round(MV25, 1), round(per_atp(), 2)) == (61.5, 59.2, 3.67) and abs(F * (150 + MV37 / 2) / 1000 - PRICE) < 0.05


def ends(n):
    """After how many teeth each of the three ATP is ready, for a ring with n teeth."""
    return [-(-k * n // 3) for k in (1, 2, 3)]


assert (ends(8), ends(10), ends(14)) == ([3, 6, 8], [4, 7, 10], [5, 10, 14])


def wheel(c, x, y, s=1.0, holder=True, head_=True, spots=True):
    """ATP synthase from the side with the middle of its ring at (x, y). At s = 1 it reaches from y + 0.8 to y - 3.5 and from x - 1.2 to x + 1.6."""
    at = lambda u, v: (x + s * u, y + s * v)
    if holder:
        arm = [at(1.1, -0.45), at(1.5, -0.7), at(1.55, -1.4), at(1.5, -2.6), at(1.2, -3.25), at(0.5, -3.42), at(0.0, -3.4)]
        c.path(arm, color=BODY, width=8.5 * s)
        c.path(arm, color=STAND, width=8.5 * s - 2.2)
        c.segment(at(0.01, -3.26), at(0.01, -3.54), color=BODY, width=1.2)
        c.rounded_rect(*at(0.72, -0.68), *at(1.32, 0.68), 0.12 * s, fill=STAND, color=BODY, width=1.2)
    if head_:
        for k in (-1, 1):
            c.polygon(oval(*at(0.6 * k, -2.42), 0.56 * s, 0.84 * s), fill=STAND, color=BODY, width=1.2)
    c.polygon([at(u, v) for u, v in ((-0.42, -0.74), (-0.36, -1.05), (-0.13, -1.25), (-0.02, -1.75), (-0.2, -2.3), (-0.08, -3.0), (0.1, -3.05), (0.16, -2.3),
                                     (0.3, -1.75), (0.17, -1.2), (0.38, -1.05), (0.42, -0.74))], fill=tint(TURN, 0.35), color=TURN, width=1.3)
    c.rounded_rect(*at(-0.76, -0.8), *at(0.76, 0.8), 0.14 * s, fill=tint(TURN, 0.5), color=TURN, width=1.4)
    for u in (-0.42, 0.0, 0.42):
        c.segment(at(u, -0.78), at(u, 0.78), color=TURN, width=1.0)
    if spots:
        for u in (-0.6, -0.21, 0.21, 0.6):
            c.circle(at(u, 0.0), 0.085 * s, fill="white", color=TURN, width=1.0)


def small(c, x, y, turn=270, s=0.5):
    """The sign of the wheel: ring, shaft and head in a row, with the head in the direction turn."""
    t = math.radians(turn)
    at = lambda u, v: (x + s * (u * math.cos(t) - v * math.sin(t)), y + s * (u * math.sin(t) + v * math.cos(t)))
    c.polygon([at(0.5, -0.13), at(1.5, -0.13), at(1.5, 0.13), at(0.5, 0.13)], fill=tint(TURN, 0.35), color=TURN, width=1.0)
    c.polygon([at(-0.55, -0.6), at(0.55, -0.6), at(0.55, 0.6), at(-0.55, 0.6)], fill=tint(TURN, 0.45), color=TURN, width=1.2)
    for v in (-0.2, 0.2):
        c.segment(at(-0.55, v), at(0.55, v), color=TURN, width=0.8)
    c.circle(at(2.0, 0), 0.72 * s, fill=STAND, color=BODY, width=1.2)
    return at


def ring(c, x, y, r, n=8, turn=0.0, load=(), signs=True):
    """The ring from above with n teeth, the first one in the direction turn, and the others clockwise. load has the teeth with an H+; the others have a charge."""
    c.circle((x, y), 0.78 * r, fill="white", color=TURN, width=0.8)
    far, big = 0.78 * r, 0.78 * r * math.sin(math.pi / n)
    pts = []
    for k in range(n):
        a = math.radians(turn - 360 * k / n)
        c.circle((x + far * math.cos(a), y + far * math.sin(a)), big, fill=tint(TURN, 0.5), color=TURN, width=1.2)
        pts.append((x + (far + 0.35 * big) * math.cos(a), y + (far + 0.35 * big) * math.sin(a)))
    if signs:
        for k, (u, v) in enumerate(pts):
            q = min(0.17, 0.42 * big)
            if k in load:
                proton(c, u, v, q)
            else:
                c.circle((u, v), q, fill="white", color=ELECTRON, width=1.2)
                c.segment((u - 0.55 * q, v), (u + 0.55 * q, v), color=ELECTRON, width=1.3)
    return pts


INKS = {"open": "white", "loose": tint(PHOSPHATE, 0.88), "tight": tint(PHOSPHATE, 0.62)}


def head(c, x, y, r, lean=90, names=("A", "C", "B"), full=True):
    """The head from above. The shaft leans in the direction lean, on the open pocket; clockwise from it come the tight and the loose one.
    names are those of the pockets at the top, at the lower right and at the lower left. Gives the middles of the open, the tight and the loose pocket."""
    c.circle((x, y), r, n=80, fill=STAND, color=BODY, width=1.3)
    out = []
    for k, state in enumerate(("open", "tight", "loose")):
        a = math.radians(lean - 120 * k)
        u = np.array([math.cos(a), math.sin(a)])
        p = np.array([x, y]) + 0.62 * r * u
        size = {"open": 0.33, "tight": 0.25, "loose": 0.29}[state] * r
        if state == "open":                         # a way out to the water
            side = np.array([-u[1], u[0]]) * 0.62 * size
            c.polygon([tuple(p + side), tuple(p - side), tuple(p - side + 0.42 * r * u), tuple(p + side + 0.42 * r * u)], fill="white", color=None)
            for j in (-1, 1):
                c.segment(tuple(p + j * side + 0.7 * size * u), tuple(p + j * side + 0.36 * r * u), color=BODY, width=1.3)
        c.polygon(oval(*p, size, size, 40), fill=INKS[state], color=None if state == "open" else PHOSPHATE, width=1.2)
        if state == "open":
            arc = [math.atan2(u[1], u[0]) + math.radians(b) for b in range(42, 319, 6)]
            c.path([(p[0] + size * math.cos(b), p[1] + size * math.sin(b)) for b in arc], color=BODY, width=1.3)
        elif full:
            if state == "tight":
                atp(c, p[0], p[1] - 0.05 * r, 0.62 * size, "")
            else:
                adp(c, p[0] - 0.12 * size, p[1] - 0.05 * r, 0.55 * size, "")
                phosphate(c, p[0] + 0.62 * size, p[1] + 0.35 * size, 0.13 * size, "")
        spot = round((90 - math.degrees(a)) / 120) % 3
        if names:
            v = np.array([x, y]) + 1.0 * r * np.array([math.cos(a + 0.62), math.sin(a + 0.62)])
            c.circle(tuple(v), 0.2, fill="white", color=BODY, width=0.9)
            say(c, *v, names[spot], size=SMALL)
        out.append(p)
    a = math.radians(lean)
    pts = []
    for k in range(40):                             # an egg with its tip on the open pocket
        b = 2 * math.pi * k / 40
        far = r * (0.17 + 0.12 * max(0.0, math.cos(b)) ** 3)
        pts.append((x + far * math.cos(a + b), y + far * math.sin(a + b)))
    c.polygon(pts, fill=tint(TURN, 0.35), color=TURN, width=1.4)
    return out


def round_arrow(c, x, y, r, a, b, color=TURN, width=1.8, dash="solid"):
    """An arrow along a circle from the angle a to the angle b in degrees."""
    c.path([(x + r * math.cos(math.radians(a + (b - a) * k / 40)), y + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)], color=color, width=width,
           dash=dash, arrow="->")


def heat(c, x, y, n=3, s=0.5, color=LABEL):
    """Wavy lines that rise from (x, y): heat."""
    for k in range(n):
        u = x + (k - (n - 1) / 2) * 0.42 * s
        c.path([(u + 0.1 * s * math.sin(2 * math.pi * j / 12), y + s * j / 18) for j in range(19)], color=color, width=1.4)


__all__ = ["BODY", "CARBON", "COST", "ELECTRON", "F", "GIBBS", "GREY", "LABEL", "MV25", "MV37", "Map", "OXYGEN", "PHOSPHATE", "PRICE", "PROTON", "Plot", "R", "RIGHT",
           "SMALL", "STAND", "TURN", "WARM", "WATER", "WRONG", "adp", "atp", "bend", "card", "cross", "electron", "ends", "head", "heat", "hook", "lines", "machine", "mitochondrion",
           "note", "np", "oval", "page", "per_atp", "person", "phosphate", "proton", "rect", "ring", "round_arrow", "say", "small", "tint", "tray", "two", "wall", "water", "wheel",
           "yield_of_glucose"]
