"""S15, Chapter 3, fig:tbl-gas-does-not-fit. One mole of a gas beside one mole of water, at one scale."""

from _s15 import MARK, page
from _s15_03 import LOOK, cube, edge, words

from chb.figlib import figure, tint
from chb.figlib import chem as ch

W = 5.03
K = 0.17                                           # cm on the page for 1 cm
GAS = (8.314462618 * 298.15 / 1e5 * 1e6) ** (1 / 3)     # the edge of the cube in cm
assert round(GAS) == 29
assert f"{GAS ** 3 / 1000:.1f}" == "24.8"


@figure("s15-03-gas-does-not-fit", size=(W, 2.95), kind="drawing",
        alt="A large cube with an edge of 29 cm, one mole of a gas at 25 degrees Celsius and 1 bar, 24.8 L, with a few molecules of oxygen far apart in it. Beside it a small cube with an edge of 2.6 cm, one mole of water, 18 mL.")
def f(c):
    page(c, W, 2.95)
    a = K * GAS
    cube(c, 0.4, 0.5, a, tint("#1D6FB8", 0.93), k=0.3)
    box_ = ch.box(c, 0.55, 0.65, 0.25 + a, 0.35 + a)
    ch.fill(c, box_, {"O2": 7}, r=0.17, seed=3)
    c.text((2.9, 0.15), "one mole of a gas, 24.8 L")
    w = K * edge("water")
    cube(c, 9.0, 0.5, w, LOOK["water"], k=0.3)
    c.text((9.3, 0.15), "one mole of water, 18 mL")
    x = 0.4 + a * 1.3 + 0.25
    c.segment((x, 0.5 + 0.3 * a), (x, 0.5 + 1.3 * a), color=MARK, width=0.9)
    for y in (0.5 + 0.3 * a, 0.5 + 1.3 * a):
        c.segment((x - 0.12, y), (x + 0.12, y), color=MARK, width=0.9)
    c.text((x + 0.1, 0.5 + 0.8 * a), "29 cm", pos="right", color=MARK)
    c.text((9.0 + 1.35 * w, 0.95), "2.6 cm", pos="right", color=MARK)
    words(c, 8.6, 5.6, ["25 °C and 1 bar", "seven drawn molecules", "stand for the whole mole"], pos="right", color="mutedtext")
