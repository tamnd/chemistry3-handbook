"""S15, Chapter 2, fig:doz-stack-to-the-sun. The height of a stack of sheets on a line of powers of ten."""

from _s15 import MARK, page, powers
from _s15_02 import N_A, words

from chb.figlib import FULL, figure

SHEET = 1e-7                                       # km, 0.1 mm
MOON, SUN = 385000, 149.598e6                      # km, refs nasamoon2026 and nasaearth2024
MOLE = N_A * SHEET
assert round(MOLE / 1e16, 1) == 6.0 and round(MOLE / SUN / 1e8, 1) == 4.0
assert round(1e10 * SHEET) == 1000 and round(500 * SHEET * 1e5) == 5


@figure("s15-02-stack-to-the-sun", size=(FULL, 2.0), kind="graph",
        alt="A line of powers of ten for the height of a stack in kilometres, from a millionth of a kilometre to ten to the 18. A pack of 500 sheets is 5 cm high. Ten thousand million sheets "
            "are 1,000 km. Then come the Moon at 385,000 km, the Sun at 150 million km, and far to the right one mole of sheets at 6.0 times ten to the 16 km.")
def stack(c):
    page(c, FULL, 2.0)
    at = powers(c, 0.45, 12.4, 2.5, -6, 18, every=2)
    for km, lines, side, colour in ((500 * SHEET, ["500 sheets", "5 cm"], 1, "ink"), (1000, ["10¹⁰ sheets", "1,000 km"], 1, "ink"), (MOON, ["the Moon"], -1, "ink"),
                                    (SUN, ["the Sun"], -1, "ink"), (MOLE, ["1 mol of sheets", "6.0 × 10¹⁶ km"], 1, MARK)):
        x = at(km)
        c.circle((x, 2.5), 0.1, color=colour, fill=colour, width=0.4)
        if side > 0:
            c.segment((x, 2.6), (x, 3.3), color=colour, width=0.7)
            words(c, min(max(x, 0.95), 12.2), 4.1, lines, pos="center", color=colour)
        else:
            c.segment((x, 1.84), (x, 1.5), color=colour, width=0.7)
            words(c, x + (-0.4 if km == MOON else 0.4), 1.2, lines, pos="center", color=colour)
    a, b = at(SUN), at(MOLE)
    c.arrow((a + 0.05, 0.62), (b, 0.62), color=MARK, width=0.9)
    c.text(((a + b) / 2, 0.25), "400 million times as far", pos="center", color=MARK)
    c.segment((b, 1.84), (b, 0.5), color=MARK, width=0.5, dash="dashed")
    c.text((13.35, 1.75), "km", pos="left", gap=0)
