"""P5, Chapter 6, fig:nmd-sum. Two single steps and one photon that does both."""

from _p5 import SHAKE, page, says

from chb.figlib import figure

ONE, TWO, BOTH = 1388.15, 2349.1, 3715.0
assert round(ONE + TWO, 1) == 3737.2 and round(ONE + TWO - BOTH) == 22


@figure("p5-06-sum-and-difference", size=(5.3, 2.6), kind="energy-profile",
        alt="Left, two arrows one on top of the other: the first from 0 to 1388, the second 2349 more, up to 3737. Right, one long arrow from 0 to 3715, which ends 22 lower.")
def both(c):
    page(c, 5.3, 2.6)
    y = lambda e: 0.9 + e / 3737 * 4.9
    c.segment((1.2, y(0)), (11.6, y(0)), width=1.3)
    c.text((11.7, y(0)), r"\strut rest", pos="right", size="small", gap=0)
    c.segment((1.6, y(ONE)), (4.2, y(ONE)), width=1.3)
    c.arrow((2.9, y(0)), (2.9, y(ONE)), color=SHAKE, width=1.6)
    c.arrow((2.9, y(ONE)), (2.9, y(ONE + TWO)), color="#0F766E", width=1.6)
    c.text((3.05, y(ONE / 2)), r"\strut 1388, in step", pos="right", size="small", gap=0)
    c.text((3.05, y(ONE + TWO / 2)), r"\strut 2349, against each other", pos="right", size="small", gap=0)
    c.segment((1.6, y(ONE + TWO)), (11.2, y(ONE + TWO)), width=0.9, dash="dashed")
    c.text((1.5, y(ONE + TWO)), r"\strut 3737", pos="left", size="small", gap=0)
    c.arrow((9.0, y(0)), (9.0, y(BOTH) - 0.12), color="ink", width=2.0)
    c.segment((7.8, y(BOTH) - 0.12), (10.2, y(BOTH) - 0.12), width=1.3)
    c.text((9.15, y(BOTH / 2)), r"\strut 3715, both at once", pos="right", size="small", gap=0)
    c.text((11.3, y(BOTH) - 0.02), r"\strut 22 less", pos="right", size="small", gap=0)
    says(c, 13.2, 0.3, "measured places in cm$^{-1}$, the gap at the top drawn larger")
