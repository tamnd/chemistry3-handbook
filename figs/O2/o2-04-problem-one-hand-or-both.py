"""O2, Chapter 4, fig:gri-problem-hands. Three flat C=O compounds with a hydride above and one below."""

from _o2 import IN, page
from _o2_04 import flat, hydride, say, tag

from chb.figlib import FULL, figure

H = 2.05


@figure("o2-04-problem-one-hand-or-both", size=(FULL, H), kind="drawing",
        alt="Three flat molecules, each on a leaning plate, with the oxygen atom at the right, one group at the back left and one at the front left. First acetone with two CH3 groups. Then butan-2-one with "
            "C2H5 behind and CH3 in front. Last pentan-3-one with two C2H5 groups. A hydride stands above and one below each plate, with an arrow to the carbon atom.")
def hands(c):
    page(c, FULL, H)
    me, et = r"\mathrm{CH_3}", r"\mathrm{C_2H_5}"
    for x, name, back, front in ((2.35, "acetone", me, me), (6.85, "butan-2-one", et, me), (11.35, "pentan-3-one", et, et)):
        y = 2.75
        flat(c, x, y, r"\mathrm{O}", back, front, long=1.05)
        for s in (1, -1):
            hydride(c, x, y + 1.85 * s)
            c.arrow((x, y + 1.6 * s), (x, y + 0.95 * s), color=IN, width=1.0)
        say(c, x, 0.25, name, "mutedtext")
