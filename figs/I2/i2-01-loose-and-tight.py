"""I2, Chapter 1, fig:wer-loose-tight. The two places of a chlorine atom in the theory of the chain."""

from _i2_01 import INSIDE, OUTSIDE, chain, page, panel

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-loose-and-tight", size=(FULL, 1.55), aspect="auto", kind="structure",
        alt="Left, a chlorine at the end of a chain: cobalt, two ammonia, chlorine. It is brown and marked loose, and silver finds it at once. "
            "Right, a chlorine directly on the cobalt. It is blue and marked tight, and silver does not find it.")
def loose_and_tight(c):
    page(c, FULL, 1.55)
    panel(c, 0.1, 0.1, 7.3, 3.8)
    panel(c, 7.6, 0.1, 13.36, 3.8)
    chain(c, 1.7, 2.75, "Co", ("Cl",), (2,), ways=((1, 0),), step=1.3, r=0.4, rm=0.42)
    chain(c, 9.8, 2.75, "Co", ("Cl",), (0,), ways=((1, 0),), step=1.4, r=0.4, rm=0.42)
    c.text((3.7, 1.5), r"\strut \textbf{loose:} at the end of the chain", color=OUTSIDE, gap=0)
    c.text((3.7, 0.8), r"\strut silver finds it at once", gap=0)
    c.text((10.48, 1.5), r"\strut \textbf{tight:} on the metal", color=INSIDE, gap=0)
    c.text((10.48, 0.8), r"\strut silver does not find it", gap=0)
