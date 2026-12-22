"""P1, Chapter 9, fig:bon-crossing-distance. Two ions against two atoms: from which distance the jump pays."""

from _p1_09 import COULOMB, GAS_PAIR, JUMP, MARK, anion, cation, one

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-09-crossing-distance", size=(FULL, 3.2), kind="graph",
        alt="Energy of one mole of pairs against the distance of sodium and chlorine, from 200 to 1600 pm. A level "
            "dashed line at zero is the pair of neutral atoms. The curve of the two ions starts at minus 441 kJ/mol at "
            "236 pm, rises, crosses the line at 943 pm and comes near 147 kJ/mol far away.")
def crossing_distance(c):
    f = ph.Frame(c, (0, 1600), (-500, 200), box=(0, 0, 11.4, 6.4))
    f.axes("d", "E", "pm", "kJ/mol", xticks=range(0, 1601, 200), yticks=range(-500, 201, 100), grid=False)
    c.path([f(0, 0), f(1600, 0)], color="ink", width=1.4)
    c.path([f(0, JUMP), f(1600, JUMP)], color="muted", width=0.7, dash="dashed")
    ds = [GAS_PAIR + 4 * k for k in range(342)]
    f.curve((ds, [JUMP - COULOMB / d for d in ds]), color=MARK)
    low, cross = JUMP - COULOMB / GAS_PAIR, COULOMB / JUMP
    f.point(GAS_PAIR, low)
    c.text(f(GAS_PAIR, low), f"{GAS_PAIR:.0f} pm: {-low:.0f} below the atoms", pos="right", gap=6)
    f.point(cross, 0)
    c.text(f(cross, 0), f"{cross:.0f} pm: here the ions win", pos="below right", gap=5)
    c.text(f(200, 0), "two atoms", pos="above right", gap=3)
    c.text(f(560, -90), "two ions", color=MARK, pos="below right", gap=3)
    c.text(f(1600, JUMP), f"{one(JUMP)}: two ions far apart", pos="above left", gap=4)
    x, y = f(700, -330)
    cation(c, x, y, r=0.36)
    anion(c, x + 2.6, y, r=0.55)
    c.arrow((x + 0.42, y), (x + 1.0, y), color="#1D4ED8", width=1.6)
    c.arrow((x + 1.99, y), (x + 1.41, y), color="#1D4ED8", width=1.6)
