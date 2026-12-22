"""F4, Chapter 9, fig:grp-opening. Four smells of a kitchen and a bathroom, and the four molecules with their endings."""

import numpy as np
from _f4_groups import bent, ending, has, marked, page, tint

from chb.figlib import FULL, figure, molecules

VINEGAR = has(molecules.structure("structures/ethanoic-acid.yaml"), "acid")
REMOVER = has(molecules.structure("structures/acetone.yaml"), "ketone")
WINE = has(molecules.structure("structures/ethanol.yaml"), "alcohol")
FRUIT = has(molecules.structure("structures/ethyl-butanoate.yaml"), "ester")


@figure("f4-09-opening-four-smells", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four pictures in a row with a molecule under each. A bottle of vinegar and ethanoic acid. A bottle of nail polish remover and "
            "propan-2-one. A glass of wine and ethanol. A pineapple and ethyl butanoate. In each drawing the part with the oxygen has a "
            "coloured band, and the end of the name has the same colour: -oic acid, -one, -ol, -oate.")
def opening_four_smells(c):
    page(c, FULL, 2.75)
    xs = (1.55, 4.45, 7.05, 10.75)
    bottle(c, xs[0], 4.45, "VINEGAR", "#B45309")
    bottle(c, xs[1], 4.45, "REMOVER", "#DB2777")
    glass(c, xs[2], 4.45)
    pineapple(c, xs[3], 4.45)
    for x, mol, name, tail in ((xs[0], VINEGAR, "ethanoic acid", "oic acid"), (xs[1], REMOVER, "propan-2-one", "one"),
                               (xs[2], WINE, "ethanol", "ol"), (xs[3], FRUIT, "ethyl butanoate", "oate")):
        kind = {"oic acid": "acid", "one": "ketone", "ol": "alcohol", "oate": "ester"}[tail]
        marked(c, bent(mol, 30, -30, 30, 90, -30, 30, -30) if mol is FRUIT else mol, (x, 2.75), bond=0.72, r=0.2)
        ending(c, (x, 1.25), name, tail, kind, size="normalsize")
    c.text((xs[3], 0.6), "one of the molecules", color="mutedtext")
    c.text((xs[2], 0.6), "one of the molecules", color="mutedtext")


def bottle(c, x, y, label, colour):
    c.path([(x - 0.55, y), (x + 0.55, y), (x + 0.55, y + 1.25), (x + 0.2, y + 1.6), (x + 0.2, y + 1.95), (x - 0.2, y + 1.95), (x - 0.2, y + 1.6),
            (x - 0.55, y + 1.25)], fill=tint(colour, 0.75), width=1.0, closed=True)
    c.rounded_rect(x - 0.26, y + 1.95, x + 0.26, y + 2.2, 0.04, fill="#64748B", width=0.8)
    c.rounded_rect(x - 0.86, y + 0.32, x + 0.86, y + 0.88, 0.05, fill="white", width=0.7)
    c.text((x, y + 0.6), rf"\strut {label}", size="scriptsize")


def glass(c, x, y):
    t = np.linspace(-0.5 * np.pi, 0.28 * np.pi, 30)
    right = [(x + 0.62 * np.cos(u), y + 1.4 + 0.72 * np.sin(u)) for u in t]
    bowl = [(2 * x - a, b) for a, b in reversed(right)] + right
    wine = [(a, b) for a, b in bowl if b <= y + 1.45]
    c.path(wine, fill=tint("#9F1239", 0.35), color=None, closed=True)
    c.path(bowl, width=1.1)
    c.segment((x, y + 0.68), (x, y + 0.06), width=1.4)
    c.path([(x - 0.45, y), (x + 0.45, y), (x, y + 0.1)], width=1.0, closed=True, fill="light")


def pineapple(c, x, y):
    body = [(x + 0.58 * np.cos(u), y + 0.75 + 0.75 * np.sin(u)) for u in np.linspace(0, 2 * np.pi, 60)[:-1]]
    for deg, size in ((90, 0.95), (70, 0.9), (110, 0.9), (48, 0.75), (132, 0.75)):
        a = np.radians(deg)
        tip = (x + size * np.cos(a), y + 1.4 + size * np.sin(a))
        side = (-0.11 * np.sin(a), 0.11 * np.cos(a))
        c.path([(x + side[0], y + 1.4 + side[1]), tip, (x - side[0], y + 1.4 - side[1])], fill=tint("#4D7C0F", 0.35), width=0.7, closed=True)
    c.path(body, fill=tint("#CA8A04", 0.55), width=1.0, closed=True)
    for k in range(-4, 5):
        for s in (1, -1):
            pts = [(u, y + 0.75 + s * 0.9 * (u - x) + 0.3 * k) for u in np.linspace(x - 0.58, x + 0.58, 80)]
            pts = [p for p in pts if ((p[0] - x) / 0.56) ** 2 + ((p[1] - y - 0.75) / 0.73) ** 2 < 1]
            if len(pts) > 1:
                c.segment(pts[0], pts[-1], width=0.5, color="#854D0E")
