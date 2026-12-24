"""Shared by the figures of Chapter 6 of O2: the keto and enol forms, the acid numbers of the C-H acids and of the bases, the bottle, and a sheet
with the larger number on the left. The canvas is in centimetres (_o2.page)."""

import math

import numpy as np
from _o2 import CENTRE, OUT, tint
from _o2_01 import S3, middle, say, shape
from _o2_numbers import ENOL, PKA

from chb.figlib.tikz import BACK, FILL

ENOL_INK, KETO_INK, HOP = "#1D4ED8", OUT, "#BE123C"      # the enol, the keto form, and the hydrogen atom that moves
DEUTER = "#86198F"
RT10 = 5.708                                             # RT ln 10 at 25 °C, in kJ/mol
ROOM = {"cyclohexane": 42, "gas": 11.7, "toluene": 10, "tetrahydrofuran": 7.2, "CDCl3": 5.7, "dimethyl sulfoxide": 2, "water": 0.23}
METHANE = 56                                             # an estimate, en.wikipedia.org/wiki/Carbanion

S = S3
DIONE = shape("keto form", "CC(=O)C([H])([H])C(=O)C",
              [(-2 * S, -0.5), (-S, 0), (-S, 1), (0, -0.5), (-0.42, -1.4), (0.42, -1.4), (S, 0), (S, 1), (2 * S, -0.5)])
RING = shape("enol form", "CC(O[H])=C([H])C(=O)C",
             [(-2 * S, -1), (-S, -0.5), (-S, 0.5), (0.02, 0.86), (0, -1), (0, -1.95), (S, -0.5), (S, 0.5), (2 * S, -1)])
ETHANAL = shape("keto form of ethanal", "[H]CC([H])=O", [(-1.35, 0.36), (-S, -0.5), (0, 0), (S, -0.5), (0, 1)])
ETHENOL = shape("enol form of ethanal", "C=C([H])O[H]", [(-S, -0.5), (0, 0), (S, -0.5), (0, 1), (0.86, 1.45)])

# The ring of five of the problem on the two sides: methyl on C2, C=O at the top. The numbers of the atoms: 1 methyl, 2 its carbon atom
_P = [(0.0, 0.8507), (-0.8090, 0.2629), (-0.5, -0.6882), (0.5, -0.6882), (0.8090, 0.2629)]
_ME, _H, _O = (-1.72, 0.68), (-1.62, -0.27), (0.0, 1.8507)
FIVE = shape("(R)-2-methylcyclopentan-1-one", "C[C@]1([H])CCCC1=O", [_ME, _P[1], _H, _P[2], _P[3], _P[4], _P[0], _O])
FIVE_MIRROR = shape("(S)-2-methylcyclopentan-1-one", "C[C@@]1([H])CCCC1=O", [_ME, _P[1], _H, _P[2], _P[3], _P[4], _P[0], _O])
FIVE_OPEN = shape("the enolate on the open side", "C[C@]1([H])CCC=C1[O-]", [_ME, _P[1], _H, _P[2], _P[3], _P[4], _P[0], _O])
FIVE_FLAT = shape("the enolate on the methyl side", "CC1=C([O-])CCC1", [_ME, _P[1], _P[0], _O, _P[4], _P[3], _P[2]])


# The enolate of ethanal in the rough model (Q1, Chapter 12) with h = 1 and k = 1 for oxygen: O, C and the alpha carbon. The extra charge in e, and the
# share of the highest filled pair. figs/O2/o2-06-charge-and-cloud.py computes both again.
EXTRA = {"O": -0.785, "C": 0.086, "alpha": -0.301}
SHELF = {"O": 0.349, "C": 0.108, "alpha": 0.543}
# Its places in angstroms, flat like a table: the alpha carbon, C, O, two H and one H. Lengths by hand: C-C 1.38, C-O 1.27, C-H 1.09, all angles 120 degrees
FLAT = [(-1.195, 0, 0.69), (0, 0, 0), (1.1, 0, 0.635), (-1.195, 0, 1.78), (-2.139, 0, 0.145), (0, 0, -1.09)]


def share(difference):
    """The share of enolate at equal amounts of acid and base. difference is pKa(HB) - pKa(HA)."""
    r = 10 ** (difference / 2)
    return r / (1 + r)


def halo(c, p, colour=HOP, r=0.21):
    """A pale disc behind one atom."""
    c.circle(p, r, color=None, fill=tint(colour, 0.72), layer=FILL)


def forms(c, m, x, y, bond, hop, colour=HOP, r=0.21, **kw):
    """One form with its middle at (x, y), and a pale disc behind the hydrogen atom hop that moves. Gives the drawing."""
    d = middle(c, m, x, y, bond, **kw)
    if hop:
        halo(c, d.atom(hop), colour, r)
    return d


def bottle(c, x, y, w=2.5, h=4.2, level=0.72, liquid="#DCE9F5"):
    """A bottle with a stopper, its left lower corner at (x, y)."""
    neck, shoulder = 0.3 * w, 0.7 * h
    mid = x + w / 2
    side = [(x + 0.15, y), (x, y + 0.15), (x, y + shoulder), (mid - neck / 2, y + 0.84 * h), (mid - neck / 2, y + 0.95 * h)]
    body = side + [(2 * mid - a, b) for a, b in reversed(side)]
    top = y + level * shoulder
    c.path([(x + 0.15, y), (x, y + 0.15), (x, top), (x + w, top), (x + w, y + 0.15), (x + w - 0.15, y)], color=None, closed=True, fill=liquid, layer=FILL)
    c.path(body, color="ink", width=1.1, closed=True)
    c.segment((x, top), (x + w, top), color="muted", width=0.7)
    c.rounded_rect(mid - 0.62 * neck, y + 0.95 * h, mid + 0.62 * neck, y + 1.06 * h, 0.05, color="ink", width=1.0, fill="#D6B98C")


def panel(c, x0, y0, x1, y1, fill="white", colour="light"):
    c.rounded_rect(x0, y0, x1, y1, 0.13, color=colour, width=0.8, fill=fill, layer=BACK)


def axis(c, x0, x1, y, marks, at, words=str, size=0.11):
    """A line with ticks. marks are the numbers, at gives the x of a number."""
    c.segment((x0, y), (x1, y), color="ink", width=0.8)
    for v in marks:
        c.segment((at(v), y), (at(v), y - size), color="ink", width=0.7)
        say(c, at(v), y - size - 0.24, words(v), "mutedtext")


def lorentz(x, places, half):
    """The height of a sum of lines at x: places is [(shift, height)]."""
    return sum(h * half ** 2 / ((x - s) ** 2 + half ** 2) for s, h in places)


def trace(c, at, y, places, half, tall, colour, left, right, n=900):
    """One set of lines over a base line at y. at gives the x of a shift, tall the height in cm of the height 1."""
    grid = set(np.linspace(right, left, n))
    for s, _ in places:
        grid |= {s + half * k / 4 for k in range(-40, 41) if right <= s + half * k / 4 <= left}
    c.path([(at(v), y + tall * lorentz(v, places, half)) for v in sorted(grid)], color=colour, width=1.0)


def smooth(points, n=60):
    """A curve with level points through (x, y) pairs: hills and valleys."""
    out = []
    for (a, p), (b, q) in zip(points, points[1:], strict=False):
        for k in range(n):
            t = k / n
            out.append((a + (b - a) * t, p + (q - p) * (1 - math.cos(math.pi * t)) / 2))
    return [*out, points[-1]]


__all__ = ["CENTRE", "DEUTER", "DIONE", "ENOL", "ENOL_INK", "ETHANAL", "ETHENOL", "EXTRA", "FIVE", "FIVE_FLAT", "FIVE_MIRROR", "FIVE_OPEN", "FLAT", "HOP", "KETO_INK", "METHANE", "PKA", "RING", "ROOM", "RT10", "S", "SHELF", "axis",
           "bottle", "forms", "halo", "lorentz", "panel", "share", "smooth", "trace"]
