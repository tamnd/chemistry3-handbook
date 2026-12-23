"""S14, Chapter 4, fig:shr-six-small-molecules. Six molecules in three rows: with circles, with dots and with lines."""

from _s14_04 import AMMONIA, CH3CL, H2S, HF, METHANE, WATER, draw, page, rings, words
from chb.figlib import FULL, figure

SIX = [(WATER, r"$\mathrm{H_2O}$", 0, 0.2), (AMMONIA, r"$\mathrm{NH_3}$", 0, 0.25), (METHANE, r"$\mathrm{CH_4}$", 0, 0), (HF, r"$\mathrm{HF}$", -0.35, 0),
       (H2S, r"$\mathrm{H_2S}$", 0, 0.2), (CH3CL, r"$\mathrm{CH_3Cl}$", -0.3, 0)]


@figure("s14-04-six-small-molecules", size=(FULL, 3.3), kind="drawing",
        alt="Water, ammonia, methane, hydrogen fluoride, hydrogen sulfide and chloromethane in three rows. First row: circles that overlap "
            "with the shared pairs in the overlap. Second row: symbols and dots. Third row: a line for each shared pair and dots for lone pairs.")
def six(c):
    page(c, FULL, 3.3)
    for y, t in ((6.75, "circles"), (4.4, "dots"), (2.1, "lines")):
        words(c, (0.05, y), t, colour="muted", size="footnotesize", pos="right")
    for y in (5.55, 3.25):
        c.segment((0.1, y), (13.36, y), color="muted", width=0.4)
    for k, (d, name, dx, dy) in enumerate(SIX):
        x = 2.2 + 2.03 * k
        rings(c, d, (x + dx, 6.75 + dy), big=0.46, small=0.33, over=0.25)
        draw(c, d, (x + dx, 4.4 + dy), bond=0.78, shared="dots")
        draw(c, d, (x + dx, 2.1 + dy), bond=0.78)
        words(c, (x, 0.5), name)
