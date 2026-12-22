"""P2, Chapter 4, fig:why-three-views-melting. Ice melts, in three views. The same 14 molecules before and after."""

import math
import random

from _p2_04 import DH_FUS, WATER, cube

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import particles as pt

A = 1.42                 # the step between two neighbours in the drawn layer of ice
R = 0.42                 # the radius of an oxygen atom
N = 14


def sites():
    """Three hexagons in a row: 14 places, each one with two or three neighbours, as in a layer of ice."""
    w = A * math.sqrt(3) / 2
    out = set()
    for k in range(3):
        for i in range(6):
            a = math.radians(30 + 60 * i)
            out.add((round(2 * w * k + A * math.cos(a), 6), round(A * math.sin(a), 6)))
    assert len(out) == N
    return sorted(out)


def hydrogens(places, seed=3):
    """The angles of the two hydrogen atoms of each molecule. Each one points along a line of the net, and no line has
    two. The net has room for 26 of the 28, so two molecules point one hydrogen at the reader (None)."""
    rnd = random.Random(seed)
    for _ in range(100000):
        used, out, up = set(), [], 0
        for x, y in places:
            near = {round(math.degrees(math.atan2(q - y, p - x))) % 360: frozenset(((x, y), (p, q)))
                    for p, q in places if 0 < math.hypot(p - x, q - y) < 1.1 * A}
            rays = [a for a in (min(near) % 120 + 120 * k for k in range(3)) if near.get(a, 0) not in used]
            rnd.shuffle(rays)
            rays = rays[:2]
            up += 2 - len(rays)
            if not rays or up > 2:
                break
            used |= {near[a] for a in rays if a in near}
            out.append(sorted(rays) if len(rays) == 2 else [rays[0], None])
        else:
            if up == 2:
                return out
    raise RuntimeError("no arrangement found")


def in_the_net(c, p, angles):
    """One molecule of the net: hydrogen atoms that point at neighbours, or at the reader."""
    r = 0.62 * R
    for a in angles:
        if a is not None:
            ch.atom(c, (p[0] + 1.18 * R * math.cos(math.radians(a)), p[1] + 1.18 * R * math.sin(math.radians(a))),
                    "H", r=r, show="mark")
    ch.atom(c, p, "O", r=R, show="mark")
    if None in angles:
        ch.atom(c, p, "H", r=r, show="mark")


@figure("p2-04-three-views-melting", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of melting. What you see: an ice cube above, a puddle below. What the particles do: 14 water "
            "molecules in a net of hexagons above, the same 14 molecules close together with no order below. What the "
            "symbols say: H2O solid goes to H2O liquid, and the energy goes up by 6.0 kilojoules for each mole.")
def three_views_melting(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    cube(see, 3.5, 6.1, 2.4)
    see.arrow((5, 5.35), (5, 4.4), color="muted")
    cube(see, 3.7, 2.2, 2.2, 1.0)

    places = sites()
    w = A * math.sqrt(3) / 2
    for (x, y), a in zip(places, hydrogens(places), strict=True):
        in_the_net(do, (5 - 2 * w + x, 7.6 + y), a)
    do.arrow((5, 5.35), (5, 4.6), color="muted")
    rnd = random.Random(5)
    spots, _top = pt.pour([0.66] * N, 0.3, 9.7, 0.3, seed=9, filled=0.7)
    assert len(spots) == N
    for p in spots:
        ch.molecule(do, p, "H2O", r=R, turn=rnd.uniform(0, 360))

    s = symbols
    s.label((5, 9.0), r"\mathrm{H_2O(s)} \rightarrow \mathrm{H_2O(l)}", pos="center")
    lo, hi = 2.4, 6.2
    s.segment((1.0, lo), (4.6, lo), color=WATER, width=1.6)
    s.segment((5.4, hi), (9.0, hi), color=WATER, width=1.6)
    s.text((2.8, lo - 0.7), "ice")
    s.text((7.2, hi + 0.7), "water")
    s.helper((4.6, lo), (7.2, lo))
    s.arrow((7.2, lo), (7.2, hi), color="accent", width=1.1)
    s.label((6.9, (lo + hi) / 2), rf"+{DH_FUS / 1000:.1f}", pos="left", color="accent")
    s.text((5, 0.6), "kJ for each mole", color="accent")
