"""S15, Chapter 7, fig:run-corner-moves. The line of the gas for 50 mL and for 100 mL of vinegar."""

from _s15 import BUILDS, COUNTS, MARK, page
from _s15_07 import FLAT, VINEGAR, Axes, corner, dot, gas

from chb.figlib import FULL, figure

assert f"{gas(5.0, 2 * VINEGAR):.1f} {2 * FLAT:.2f}" == "2.6 3.68"


@figure("s15-07-corner-moves", size=(FULL, 3.0), kind="graph",
        alt="A graph of the grams of CO2 against the grams of soda from 0 to 9. The line for 50 mL has its corner at 3.51 g of soda and 1.84 g of gas. The line for 100 mL goes on along the same slope to 7.02 g and 3.68 g. "
            "A point at 5.0 g and 2.6 g lies on the slope.")
def f(c):
    page(c, FULL, 3.0)
    ax = Axes(c, 1.4, 1.15, 10.2, 5.6, 9, 4, 0.5, 0.5, 1, 1, digits=0)
    a = corner(c, ax, 2 * VINEGAR, 9.0, BUILDS, 1.9)
    b = corner(c, ax, VINEGAR, 9.0, COUNTS, 1.7)
    for p, words in ((a, "7.02 g"), (b, "3.51 g")):
        c.segment(ax.at(p[0], 0), ax.at(*p), color=MARK, width=0.9, dash="dashed")
        dot(c, *ax.at(*p))
        c.text((ax.x(p[0]) + 0.1, ax.y(0.35)), words, pos="right", color=MARK, halo=True)
    dot(c, *ax.at(5.0, gas(5.0, 2 * VINEGAR)), colour="ink", fill="white", r=0.12)
    c.text((ax.x(5.0) - 0.15, ax.y(2.62) + 0.15), "Chapter 6", pos="left", halo=True)
    c.text((ax.x(8.9), ax.y(3.68) - 0.3), "100 mL", pos="left", color=BUILDS, halo=True)
    c.text((ax.x(8.9), ax.y(FLAT) - 0.3), "50 mL", pos="left", color=COUNTS, halo=True)
