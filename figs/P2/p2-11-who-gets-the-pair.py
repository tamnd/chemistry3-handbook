"""P2, Chapter 11, fig:ele-who-gets-the-pair. Each shared pair goes to the atom that pulls harder: three molecules."""

import math

from _p2_11 import OUTER, PAULING, electron, shares, signed

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import molecules as mo

BIG, SMALL = 0.72, 0.32          # the area of an atom that keeps pairs, and of one that has lost them


def share(c, mol, places, pairs, under):
    """places: the middle of each atom. pairs: for each atom, the angles of its lone pairs. under: the angle of the
    oxidation number, from the middle of the atom."""
    own, numbers = shares(mol)
    drawn = [0] * len(own)
    for i, a in enumerate(mol.atoms):
        r = BIG if own[i] else SMALL
        c.circle(places[i], r, color="muted", width=0.5, fill=tint("muted", 0.86 if own[i] else 1.0), layer=BACK)
        c.label(places[i], f"\\mathrm{{{a.symbol}}}", pos="center", color=el.word_colour(a.symbol))
        for t in pairs.get(i, ()):
            for s in (-14, 14):
                u = math.radians(t + s)
                electron(c, (places[i][0] + 0.5 * math.cos(u), places[i][1] + 0.5 * math.sin(u)), 0.075)
                drawn[i] += 1
        t = math.radians(under[i])
        c.text((places[i][0] + (r + 0.3) * math.cos(t), places[i][1] + (r + 0.3) * math.sin(t)), signed(numbers[i]))
    for b in mol.bonds:
        i, j = b.a, b.b
        if PAULING[mol.atoms[i].symbol] < PAULING[mol.atoms[j].symbol]:
            i, j = j, i
        equal = mol.atoms[i].symbol == mol.atoms[j].symbol
        t = math.atan2(places[j][1] - places[i][1], places[j][0] - places[i][0])
        for k in range(b.order):
            for s in (-1, 1):
                if equal:                                     # one electron on each side of the middle
                    owner, a, turn = (i, 0.0, 0) if s < 0 else (j, 0.0, math.pi)
                else:
                    owner, a, turn = i, 14 * s + 58 * (k - (b.order - 1) / 2), 0
                u = t + turn + math.radians(a)
                electron(c, (places[owner][0] + 0.53 * math.cos(u), places[owner][1] + 0.53 * math.sin(u)), 0.075)
                drawn[owner] += 1
    assert drawn == own, (drawn, own)


@figure("p2-11-who-gets-the-pair", size=(FULL, 2.2), kind="structure",
        alt="Three molecules with every outer electron as a dot. In water both shared pairs lie in the area of the "
            "oxygen atom: oxygen has minus two and each hydrogen plus one. In hydrogen peroxide the two oxygen atoms "
            "split the pair between them, and each has minus one. In carbon dioxide the oxygen atoms have all the "
            "shared pairs: carbon has plus four and each oxygen minus two.")
def pairs(c):
    water = mo.structure("structures/water.yaml").with_hydrogens()
    d, a = 1.24, math.radians(37.75)
    places = [(0, 0.35), (-d * math.cos(a), 0.35 - d * math.sin(a)), (d * math.cos(a), 0.35 - d * math.sin(a))]
    share(c, water, places, {0: (60, 120)}, {0: 90, 1: 270, 2: 270})
    peroxide = mo.structure("structures/hydrogen-peroxide.yaml").with_hydrogens()
    x = 3.65
    places = [(x, 0), (x + 2 * BIG, 0), (x - 0.62, 1.07), (x + 2 * BIG + 0.62, -1.07)]
    share(c, peroxide, places, {0: (200, 270), 1: (20, 90)}, {0: 270, 1: 90, 2: 0, 3: 180})
    dioxide = mo.structure("structures/carbon-dioxide.yaml").with_hydrogens()
    x = 7.7
    places = [(x, 0), (x + 1.24, 0), (x + 2.48, 0)]
    share(c, dioxide, places, {0: (120, 240), 2: (60, 300)}, {0: 90, 1: 90, 2: 90})
    for x, name in ((0, "water"), (4.37, "hydrogen peroxide"), (8.94, "carbon dioxide")):
        c.text((x, -1.75), name)
    assert OUTER["O"] == 6
