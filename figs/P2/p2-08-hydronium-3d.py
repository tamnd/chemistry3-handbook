"""P2, Chapter 8, fig:pro-hydronium-3d. An oxonium ion with three water molecules, and the short way of a proton.

The places are our own computation with PySCF 2.15.1 and geomeTRIC: B3LYP with the basis def2-SVP and density fitting,
one ion with the charge +1 in empty space, moved until the forces were gone. In liquid water the lengths change all the
time, so the figure prints two decimals only.
"""

import math

from chb.figlib import FULL, figure
from chb.figlib import elements as el

ATOMS = (("O", 0.0021, 0.0, 0.4775), ("O", 2.4294, 0.0, -0.3495), ("O", -1.2149, 2.1015, -0.3469),
         ("O", -1.2149, -2.1015, -0.3469), ("H", 0.9729, 0.0, 0.1623), ("H", -0.4840, 0.8408, 0.1635),
         ("H", -0.4840, -0.8408, 0.1635), ("H", 3.0116, 0.7722, -0.2906), ("H", 3.0116, -0.7722, -0.2906),
         ("H", -2.1748, 2.2186, -0.2868), ("H", -0.8382, 2.9924, -0.2911), ("H", -0.8382, -2.9924, -0.2911),
         ("H", -2.1748, -2.2186, -0.2868))
BONDS = ((0, 4), (0, 5), (0, 6), (1, 7), (1, 8), (2, 9), (2, 10), (3, 11), (3, 12))
HOLDS = ((4, 1), (5, 2), (6, 3))                       # the hydrogen bonds


def gap(i, j):
    return math.dist(ATOMS[i][1:], ATOMS[j][1:])


OH, HO, OO = 1.02, 1.54, 2.56
assert all(round(gap(0, h), 2) == OH and round(gap(h, o), 2) == HO and round(gap(0, o), 2) == OO for h, o in HOLDS)
assert round(OO - 2 * OH, 2) == 0.52                   # the way of the proton from the one oxygen atom to the other
assert sum(s == "H" for s, *_ in ATOMS) == 9


def project(p, turn=80, tilt=58):
    """The place on the page and the depth, after a turn about the upright axis and a tilt of it."""
    x, y, z = p
    a, b = math.radians(turn), math.radians(tilt)
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return x, z * math.cos(b) + y * math.sin(b), -y * math.cos(b) + z * math.sin(b)


def double(c, x0, x1, y, words):
    """A length with an arrow at both ends and its number above."""
    c.arrow((x0, y), (x1, y), width=0.8)
    c.arrow((x1, y), (x0, y), width=0.8)
    c.text(((x0 + x1) / 2, y), words, pos="above", gap=3)


@figure("p2-08-hydronium-3d", size=(FULL, 2.5), panels=2, kind="molecule-3d",
        alt="(a) An oxonium ion in space, a flat pyramid with an oxygen atom on top. Each of its three hydrogen atoms points "
            "to the oxygen atom of a water molecule, over a dotted line. (b) One of these three lines from the side, in two "
            "rows. Above, the proton sits 1.02 angstroms from the left oxygen atom and 1.54 from the right one, and the left "
            "one has the plus sign. Below, the proton has moved by 0.52 angstroms, and the right one has the plus sign, 2.56 "
            "angstroms away.")
def hydronium(c, d):
    at = [project(p) for _, *p in ATOMS]
    for i, j in BONDS:
        c.segment(at[i][:2], at[j][:2], width=3.2)
    for i, j in HOLDS:
        c.segment(at[i][:2], at[j][:2], width=1.2, dash="dotted")
    for k in sorted(range(len(ATOMS)), key=lambda k: at[k][2]):
        s = ATOMS[k][0]
        el.atom(c, at[k][:2], s, r=0.42 if s == "O" else 0.26, show="none" if k else "symbol", charge=0 if k else 1,
                size="small")
    c.view(-3.5, 3.5, -3.0, 3.4)
    for y, h, plus in ((1.0, OH, 0), (-1.3, OO - OH, 1)):
        d.segment((0, y), (h, y), width=3.2 if not plus else 1.2, **({"dash": "dotted"} if plus else {}))
        d.segment((h, y), (OO, y), width=3.2 if plus else 1.2, **({} if plus else {"dash": "dotted"}))
        for k, x in enumerate((0, OO)):
            el.atom(d, (x, y), "O", r=0.36, show="symbol", charge=int(k == plus), size="small")
        el.atom(d, (h, y), "H", r=0.22, show="symbol", size="small")
    double(d, 0, OH, 1.55, "1.02")
    double(d, OH, OO, 1.55, "1.54")
    d.segment((OH, 0.75), (OH, -0.72), width=0.6, dash="dashed", color="muted")
    d.arrow((OH, -0.55), (OO - OH, -0.55), width=1.6, color="accent")
    d.text((OO - OH, -0.55), "the proton: 0.52 Å", pos="right", gap=5)
    d.arrow((0, -2.0), (OO, -2.0), width=1.6, color="accent")
    d.text((OO / 2, -2.0), "the charge: 2.56 Å", pos="below", gap=3)
    d.view(-0.8, 4.0, -2.6, 2.3)
