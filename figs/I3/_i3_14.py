"""Shared by the figures of I3, Chapter 14: the heart of methylcobalamin, cobalt with its ring as a flat bar, pieces with open places, and the
numbers of the chapter.

    space(c, (3, 3), heart(), 20, 15, 0.5, tone=...)       # atoms and ties from a crystal
    cobalt(c, 3.0, 2.0, top="CH3", base=True)              # the ring as a flat bar, seen from its edge
    piece(c, 3.0, 2.0, "CH2", (30, 150))                   # a piece with two open places

The places of the atoms stand in _i3_14_places.py. Run the file to check the numbers.
"""

import csv
import math
import os

from _i3 import CARBON, DISC, EDGE, EMPTY, METAL, NITROGEN, SHORE, bold, ce, say
from _i3_14_places import COBALAMIN, RHENIUM, RHENIUM_TIES, TIES
from _i3_complex import seen

from chb.figlib import tint

GAS, H, KB, LIGHT, AVOGADRO = 8.314462618, 6.62607015e-34, 1.380649e-23, 2.99792458e8, 6.02214076e23
BODY = 310.15                                                           # K, 37 degrees
HOT = "#BE123C"                                                         # the bond that the chapter is about
WATER, VACUUM, ENZYME, THIN = 131, 172, 67, 17                          # kJ/mol, tsybizova2023 and marsh2012
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "I3", "metal-pairs", "extract")
YEAR = 365.25 * 86400


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def half_life(strength):
    """In seconds at 37 degrees, when the strength in kJ/mol is taken as the free energy of activation."""
    return math.log(2) / (KB * BODY / H * math.exp(-1000 * strength / GAS / BODY))


def photon(nm):
    """The energy of a mole of photons in kJ."""
    return H * LIGHT * AVOGADRO / nm * 1e6


COLOURS = ((380, "#5B2A86"), (420, "#4B2FC0"), (460, "#2456E0"), (490, "#11A5C9"), (520, "#1FA64A"), (560, "#A9C11E"), (580, "#F2C50F"), (610, "#F08A17"), (650, "#D8302A"), (750, "#7C1512"))


def colour(nm):
    """A colour of the page that stands for light of this wavelength."""
    for (a, u), (b, v) in zip(COLOURS, COLOURS[1:], strict=False):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(int(u[k:k + 2], 16) * (1 - t) + int(v[k:k + 2], 16) * t):02X}" for k in (1, 3, 5))
    raise ValueError(nm)


# --- atoms from a crystal

def heart(base=True):
    """Cobalt with its whole ring, the methyl group and the base, without the side chains: atoms as (kind, place), ties, names."""
    keep = [*range(24), 91, *(range(80, 91) if base else ())]
    new = {k: n for n, k in enumerate(keep)}
    return [COBALAMIN[k][1:] for k in keep], [(new[i], new[j]) for i, j in TIES if i in new and j in new], [COBALAMIN[k][0] for k in keep]


def space(c, o, atoms, ties, turn, tilt, scale, ball, tie):
    """Balls and sticks, the nearer ones later. ball(k) gives radius in centimetres, fill, colour and a sign; tie(i, j) gives colour and width."""
    at = [seen(a[1], turn, tilt) for a in atoms]
    spot = [(o[0] + scale * p[0], o[1] + scale * p[1]) for p in at]
    things = [(p[2], 1, k) for k, p in enumerate(at)]
    for i, j in ties:                                                   # the stick leaves the surface of its far atom
        far, near = (i, j) if at[i][2] <= at[j][2] else (j, i)
        things.append((at[far][2] + 1e-4, 0, (far, near, i, j)))
    for _, what, who in sorted(things, key=lambda t: (t[0], t[1])):
        if what:
            r, fill, hue, sign = ball(who)
            c.circle(spot[who], r, fill=fill, color=hue, width=0.9)
            if sign:
                c.label(spot[who], rf"\mathrm{{{sign}}}", pos="center", gap=0, size="scriptsize", tick=True)
        else:
            far, near, i, j = who
            hue, width = tie(i, j)
            d = math.dist(at[far], at[near])
            p = tuple(s + 0.9 * ball(far)[0] * (v - u) / d for s, u, v in zip(spot[far], at[far], at[near], strict=False))
            c.segment(tuple(0.75 * u + 0.25 * v for u, v in zip(p, spot[near], strict=True)), spot[near], color="white", width=width + 1.4)
            c.segment(p, spot[near], color=hue, width=width)
    return spot


# --- flat drawings

def empty(c, x, y, r=0.17, dot=False):
    """An empty place. With a dot it holds one electron."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color=EMPTY, width=1.3, dash="dashed")
    if dot:
        c.circle((x, y), 0.055, fill=EMPTY, color=EMPTY, width=0.5)


def field(c, x, y, words, hue=CARBON, w=None, h=0.27, size="small", light=0.72):
    """A small field with a formula. The words are in the short writing of ce()."""
    w = w or 0.16 + 0.088 * len(words)
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.1, color=hue, width=1.0, fill=tint(hue, light))
    say(c, x, y, ce(words), size=size)
    return w


def cobalt(c, x, y, top="CH3", base=True, metal="Co", s=1.0, bond=METAL, dash="solid", low="N", mark=None):
    """Cobalt with its ring as a flat bar, seen from the edge. top is a formula, "empty" or nothing; base is True, False (gone, an empty place) or
    None (not drawn)."""
    up, down = y + 1.0 * s, y - 0.95 * s
    if top:
        c.segment((x, y), (x, up), color=bond, width=2.4, dash=dash)
    if base:
        c.segment((x, y), (x, down), color=METAL, width=1.8)
    c.rounded_rect(x - 1.15 * s, y - 0.1 * s, x + 1.15 * s, y + 0.1 * s, 0.09 * s, color=NITROGEN, width=1.0, fill=tint(NITROGEN, 0.7))
    c.circle((x, y), (0.4 if "^" in metal else 0.3) * s, fill=DISC, color=EDGE, width=1.1)
    say(c, x, y, ce(metal), size="footnotesize")
    if top == "empty":
        empty(c, x, up, 0.19 * s)
    elif top:
        field(c, x, up, top, CARBON if top.startswith("C") else NITROGEN, h=0.24, size="footnotesize")
    if base:
        c.circle((x, down), 0.23 * s, fill=tint(NITROGEN, 0.62), color=NITROGEN, width=1.0)
        say(c, x, down, low, size="footnotesize")
    elif base is False:
        empty(c, x, down, 0.19 * s)
    if mark:
        say(c, x + 0.42 * s, y + 0.36 * s, mark, pos="right", size="footnotesize")


def piece(c, x, y, words, ways, hue=CARBON, far=0.62, r=0.13, w=None, dot=True, size="small"):
    """A piece as a field with its formula. Each of the ways, in degrees, has an open place at the end of a short line."""
    half = w or 0.16 + 0.088 * len(words)
    for a in ways:
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        edge = min(half / abs(u) if abs(u) > 1e-9 else 9, 0.27 / abs(v) if abs(v) > 1e-9 else 9)
        p = (x + (edge + far - 0.27) * u, y + (edge + far - 0.27) * v)
        c.segment((x, y), p, color=hue, width=1.5)
        empty(c, *p, r, dot)
    return field(c, x, y, words, hue, w=half, size=size)


def card(c, x, y, title, lines, total, w=3.1, h=0.42, size="footnotesize"):
    """A small count card with its upper left corner at (x, y). Gives the height of the lower edge."""
    low = y - (len(lines) + 2) * h - 0.12
    c.rounded_rect(x, low, x + w, y, 0.1, color=METAL, width=1.0, fill="white")
    c.rounded_rect(x, y - h - 0.02, x + w, y, 0.1, color=METAL, width=1.0, fill=tint(SHORE, 0.75))
    say(c, x + w / 2, y - 0.02 - h / 2, title, size=size)
    at = y - 0.06 - 1.5 * h
    for words, number in lines:
        say(c, x + 0.12, at, words, pos="right", size=size)
        say(c, x + w - 0.14, at, number, pos="left", size=size)
        at -= h
    c.segment((x + 0.1, at + h / 2), (x + w - 0.1, at + h / 2), width=0.8)
    say(c, x + 0.12, at, bold("total"), pos="right", size=size)
    say(c, x + w - 0.14, at, bold(total) if total else r"\underline{\hspace{0.6cm}}", pos="left", size=size)
    return low


def check():
    atoms, ties, names = heart()
    far = {n: 100 * math.dist(atoms[0][1], atoms[k][1]) for k, n in enumerate(names)}
    # the places are rounded to 0.01 angstrom, so a distance can be half a picometre off
    want = {r["atom"]: float(r["distance_pm"]) for r in rows("cobalt.csv")}
    assert len(want) == 6 and all(abs(far[k] - v) < 0.6 for k, v in want.items()), (want, [far[k] for k in want])
    assert sum(0 in t for t in ties) == 6
    assert abs(100 * math.dist(RHENIUM[0][1], RHENIUM[1][1]) - 223.7) < 0.2 and len(RHENIUM_TIES) == 9
    for strength, t in ((67, 0.0206), (100, 7444), (120, 1.74e7), (131, 1.238e9)):
        assert abs(half_life(strength) / t - 1) < 0.005, (strength, half_life(strength))
    assert abs(half_life(WATER) / YEAR - 39.2) < 0.1
    assert abs(photon(400) - 299.1) < 0.1 and abs(photon(520) - 230.1) < 0.1 and abs(photon(913) - 131.0) < 0.1
    for r in rows("pairs.csv"):
        assert abs(float(r["length_pm"]) / 2 / float(r["radius_pm"]) - float(r["length_over_two_radii"])) < 0.0006, r["name"]
    print("the numbers of I3, Chapter 14: checked")


if __name__ == "__main__":
    check()
