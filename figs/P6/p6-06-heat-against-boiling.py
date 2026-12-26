"""P6, Chapter 6, fig:oph-boiling. The heat that comes out against the heat that boiling takes."""

from _p6_06 import BOIL, ENERGY, FACTOR, FULL, GREY, SMALL, STEP, hatch, page, rect, words

from chb.figlib import figure


@figure("p6-06-heat-against-boiling", size=(FULL, 2.6), kind="graph",
        alt="Two bars for one mole. The change from ortho to para sets 1064 joules free. To boil the liquid takes 903 joules. The first bar "
            "is higher.")
def f(c):
    page(c, FULL, 2.6)
    y0, k = 0.95, 4.6 / 1064
    free = 0.75 * STEP
    assert round(free) == 1064
    c.segment((1.0, y0), (12.5, y0), width=1.0)
    rect(c, 2.6, y0, 5.0, y0 + k * free, color=ENERGY, fill=ENERGY, k=0.7, width=1.0)
    hatch(c, 2.6, y0, 5.0, y0 + k * free, color=ENERGY, step=0.3)
    rect(c, 8.4, y0, 10.8, y0 + k * BOIL, color=FACTOR, fill=FACTOR, k=0.7, width=1.0)
    c.segment((5.0, y0 + k * BOIL), (8.4, y0 + k * BOIL), color=GREY, width=0.7, dash="dashed")
    words(c, 3.8, y0 + k * free + 0.35, f"{free:.0f} J", color=ENERGY)
    words(c, 9.6, y0 + k * BOIL + 0.35, f"{BOIL} J", color=FACTOR)
    words(c, 3.8, 0.5, "set free by the change")
    words(c, 9.6, 0.5, "needed for boiling")
    words(c, 6.7, 4.3, "161 J more", size=SMALL, color=GREY)
    words(c, 6.7, 3.85, "than it needs", size=SMALL, color=GREY)
    assert round(free) - BOIL == 161
