"""F7, Chapter 8, fig:wig-bond-arrows. One arrow along each bond of water, ammonia and methane."""

from _f7 import page
from _f7_08 import AMMONIA, METHANE, STRETCH, WATER, ball_and_stick, formula, spot3

from chb.figlib import FULL, figure

THREE = (("H2O", "OHH", WATER, (0, 0), 0.0), ("NH3", "NHHH", AMMONIA, (18, 24), 0.0), ("CH4", "CHHHH", METHANE, (25, 18), 0.3))


@figure("f7-08-arrows-on-the-bonds", size=(FULL, 2.2), kind="drawing",
        alt="Water, ammonia and methane with one arrow on each bond. Each arrow points from the atom in the middle to a hydrogen atom: two arrows for water, three for ammonia and four for methane.")
def on_bonds(c):
    page(c, FULL, 2.2)
    for k, (f, symbols, places, (turn, tilt), low) in enumerate(THREE):
        x = 2.3 + 4.45 * k
        v = (turn, tilt, 1.5, (x, 3.65 - low))
        sticks = [(0, i) for i in range(1, len(symbols))]
        more = []
        for i in range(1, len(symbols)):
            (a, z), (b, w) = spot3([0.36 * q for q in places[i]], v), spot3([0.8 * q for q in places[i]], v)
            more.append(((z + w) / 2 + 0.05, lambda a=a, b=b: c.arrow(a, b, color=STRETCH, width=2.6)))
        ball_and_stick(c, v, symbols, places, sticks, more=more)
        c.label((x, 0.55), formula(f), pos="center")
