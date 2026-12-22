"""P2, Chapter 3, fig:hea-three-views-cooling. A salt dissolves and the water cools, in three views."""

import math

from _p2_03 import DH_COLD, HEAT_IN, ROOM, SYSTEM, T_COLD, bag, thermometer

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

N = 4                    # pairs of ions
BEFORE = {"NH4NO3": N, "H2O": 9}
AFTER = {"NH4+": N, "NO3-": N, "H2O": 9}
ch.conserved(BEFORE, AFTER)
R = 0.62


def ion(c, p, name):
    """One ion as a disc with its sign: ammonium white with a plus, nitrate grey-blue with a minus."""
    plus = name == "NH4+"
    c.circle(p, R if plus else 1.1 * R, color="ink", width=0.6, fill="white" if plus else "#B9C7D6")
    s = 0.3
    c.segment((p[0] - s, p[1]), (p[0] + s, p[1]), width=1.0)
    if plus:
        c.segment((p[0], p[1] - s), (p[0], p[1] + s), width=1.0)


def turned(x, y, ions):
    """The angle of a water molecule at (x, y) that turns its oxygen to the plus ions and its hydrogens to the minus
    ions: from the oxygen to the hydrogens it points along the field of the ions. ions has (x, y, charge)."""
    ex = sum(q * (x - a) / math.dist((x, y), (a, b)) ** 3 for a, b, q in ions)
    ey = sum(q * (y - b) / math.dist((x, y), (a, b)) ** 3 for a, b, q in ions)
    e = math.hypot(ex, ey)
    for a, b, q in ions:       # no near ion looks at the wrong end of the molecule
        d = math.dist((x, y), (a, b))
        assert d > 2.0 or q * (ex * (x - a) + ey * (y - b)) > -0.35 * e * d, (x, y, a, b)
    return math.degrees(math.atan2(ey, ex)) + 90


def crowd(c, spots, speed, ions=()):
    """Water molecules at (x, y), each with an arrow in the direction a (degrees) whose length stands for its speed.
    With ions the molecules turn to them, and the arrow leaves at the side that has no hydrogen."""
    for x, y, a in spots:
        turn = turned(x, y, ions) if ions else a + 90
        if ions:
            a = max((turn + 25, turn - 205), key=lambda b: math.cos(math.radians(b - a)))
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        ch.molecule(c, (x, y), "H2O", r=0.33, turn=turn, show="mark")
        c.arrow((x + 0.42 * u[0], y + 0.42 * u[1]), (x + (0.42 + speed) * u[0], y + (0.42 + speed) * u[1]), width=0.7)


@figure("p2-03-three-views-cooling", size=(FULL, 2.9), panels=3, kind="three-views",
        alt="Three views of a salt that dissolves in the cold pack. What you see: a bag at 20.0 degrees above and at 12.3 "
            "degrees below. What the particles do: above, a block of eight ions with plus and minus side by side, and "
            "nine fast water molecules. Below, the ions are apart, the nine water molecules are slower, and "
            "each turns its oxygen to a plus and its hydrogens to a minus. What the "
            "symbols say: NH4NO3 solid goes to NH4 plus and NO3 minus in water, and the energy goes up by 25.7 "
            "kilojoules for each mole.")
def three_views_cooling(see, do, symbols):
    ch.three_views(see, do, symbols, height=11.0)
    for y, value, grains in ((6.4, ROOM, 9), (0.9, T_COLD, 0)):
        bag(see, 0.5, y, 4.9, 3.2, grains=grains)
        thermometer(see, 6.5, y, 3.4, 0, 40, value)
        see.label((6.75, y + 3.4 * value / 40), rf"{value:.1f}\,\mathrm{{^\circ C}}", pos="right", gap=1, size="footnotesize")
    see.arrow((3.1, 5.9), (3.1, 4.6), color="muted")

    for k in range(2 * N):
        i, j = k % 4, k // 4
        ion(do, (1.0 + 1.32 * i, 6.55 + 1.32 * j), "NH4+" if (i + j) % 2 == 0 else "NO3-")
    crowd(do, [(1.0, 9.0, 75), (2.7, 10.1, 230), (4.6, 9.2, 100), (6.2, 10.1, 215), (8.7, 10.2, 200), (6.9, 8.4, 35),
               (9.2, 8.0, 260), (6.4, 6.4, 65), (8.0, 6.6, 20)], 1.0)
    do.segment((0, 5.5), (10, 5.5), color="light", width=0.6)
    apart = [(1.0, 1.0), (4.0, 0.9), (7.1, 1.1), (2.4, 2.6), (5.5, 2.7), (8.9, 2.6), (1.0, 4.3), (4.1, 4.5)]
    for k, p in enumerate(apart):
        ion(do, p, "NH4+" if k % 2 == 0 else "NO3-")
    crowd(do, [(2.5, 0.8, 80), (5.5, 0.8, 100), (8.9, 0.8, 95), (0.75, 2.65, 60), (3.9, 2.4, 100), (7.2, 2.9, 250),
               (2.6, 4.3, 330), (5.9, 4.4, 200), (8.4, 4.6, 260)], 0.45,
          [(*p, 1 if k % 2 == 0 else -1) for k, p in enumerate(apart)])

    s = symbols
    s.label((5, 9.9), r"\mathrm{NH_4NO_3(s)}", pos="center")
    s.label((5, 8.7), r"\rightarrow \mathrm{NH_4^+(aq)} + \mathrm{NO_3^-(aq)}", pos="center")
    lo, hi = 2.6, 6.4
    s.segment((0.8, lo), (4.4, lo), color=SYSTEM, width=1.6)
    s.segment((5.4, hi), (9.2, hi), color=SYSTEM, width=1.6)
    s.text((2.6, lo - 0.7), "salt, water")
    s.text((7.3, hi + 0.7), "solution")
    s.helper((4.4, lo), (7.3, lo))
    s.arrow((7.3, lo), (7.3, hi), color=HEAT_IN, width=1.1)
    s.label((7.0, (lo + hi) / 2), rf"+{DH_COLD:.1f}\ \mathrm{{kJ/mol}}", pos="left", color=HEAT_IN)
