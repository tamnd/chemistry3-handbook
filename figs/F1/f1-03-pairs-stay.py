"""F1, Chapter 3, fig:bal-pairs-stay. The violet flask while it reacts: the pairs of oxygen atoms, as peroxide or as gas, are always ten."""

from _f1_03 import FAMILY, GREEN, SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
NU = FAMILY[5]
assert (NU[0], NU[1], NU[5]) == (-2, -5, 5)
STATES = ((4, 10, 0), (2, 5, 5), (0, 0, 10))       # permanganate, peroxide, oxygen
for (m0, h0, g0), (m1, h1, g1) in zip(STATES, STATES[1:], strict=False):
    assert (m1 - m0, h1 - h0, g1 - g0) == (NU[0], NU[1], NU[5])


@figure("f1-03-pairs-stay", size=(FULL, 2.3), kind="particles",
        alt="Three boxes with ten pairs of oxygen atoms each. At the start all ten are peroxide. When the reaction has run once, five are peroxide and five are "
            "oxygen gas. When it has run twice, all ten are oxygen gas.")
def pairs_stay(c):
    for i, (m, h, g) in enumerate(STATES):
        x = 7.0 * i
        c.polygon([(x, 0), (x + 5.8, 0), (x + 5.8, 4.4), (x, 4.4)], fill="white", color="muted", width=1.0)
        for k, name in enumerate(["H2O2"] * h + ["O2"] * g):
            ch.molecule(c, (x + 1.0 + 1.9 * (k % 3) + (0 if k < 9 else 1.9), 3.75 - 0.97 * (k // 3)), name, r=0.27, shapes=SHAPES)
        c.text((x + 2.9, 4.95), ("before", "the reaction has run once", "twice")[i], pos="center")
        c.label((x + 2.9, -0.6), rf"{h}\,\mathrm{{H_2O_2}} + {g}\,\mathrm{{O_2}} = {h + g}", pos="center", color=GREEN)
        if i:
            c.arrow((x - 1.05, 2.2), (x - 0.15, 2.2), width=1.2)
    c.view(-0.2, 20.0, -1.1, 5.4)
