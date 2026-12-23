"""S15, Chapter 3, fig:tbl-gold-is-small. One mole of gold and of water as cubes at one scale, and sixteen particles of each."""

from _s15 import MARK, page
from _s15_03 import LOOK, cube, edge, turn_of, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
K = 0.85
assert abs((edge("water") / edge("gold")) ** 3 - 18.0 / 10.2) < 0.02


@figure("s15-03-gold-is-small", size=(FULL, 2.6), kind="particles",
        alt="On the left a cube of gold, 10.2 mL and 197.0 g, and a larger cube of water, 18.0 mL and 18.02 g. On the right a look inside: a square with sixteen gold atoms and a larger square with sixteen molecules of water.")
def f(c):
    page(c, FULL, 2.6)
    for x, name, v, g in ((0.7, "gold", "10.2 mL", "197.0 g"), (3.9, "water", "18.0 mL", "18.02 g")):
        a = K * edge(name)
        cube(c, x, 2.2, a, LOOK[name], k=0.32)
        words(c, x + 0.6 * a, 1.65, [f"one mole of {name}", v, g])
    c.text((3.2, 5.9), "the cubes, to one scale", color="mutedtext")
    c.text((10.2, 5.9), "a look inside, sixteen of each", color="mutedtext")
    for x, name in ((7.9, "gold"), (10.6, "water")):
        a = 2.05 * edge(name) / edge("gold")
        box_ = ch.box(c, x, 2.2, x + a, 2.2 + a)
        s = a / 4
        for i in range(16):
            p = (x + s * (i % 4 + 0.5), 2.2 + s * (i // 4 + 0.5))
            if name == "gold":
                c.circle(p, 0.5 * s, n=36, fill=LOOK["gold"], color="ink", width=0.6)
            else:
                ch.molecule(c, p, "H2O", r=0.31 * s, turn=turn_of(i))
        words(c, x + a / 2, 1.65, ["gold atoms" if name == "gold" else "water molecules"])
    c.arrow((6.95, 3.3), (7.75, 3.3), color=MARK, width=1.1)
    c.text((10.5, 0.8), "same number, and gold needs less room")
