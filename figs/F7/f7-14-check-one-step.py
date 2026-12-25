"""F7, Chapter 14, fig:flx-check-step. A form before a step, with a ring round its pivot."""

from _f7_14 import BLUE, ORANGE, five, page

from chb.figlib import FULL, figure


@figure("f7-14-check-one-step", size=(FULL, 2.5), kind="molecule-3d",
        alt="A model of phosphorus pentafluoride. Atoms 2 and 3 stand above and below on the axis. Atoms 1, 4 and 5 stand in the triangle, and atom 1 has a ring as the pivot. An arrow leads to an empty place with a question mark.")
def before(c):
    page(c, FULL, 2.5)
    five(c, (-24, 16, 1.3, (3.4, 3.4)), order=(2, 3, 1, 4, 5), pivot=True, fills=(ORANGE, ORANGE, BLUE, BLUE, BLUE), r=0.34)
    c.arrow((6.0, 3.4), (7.6, 3.4), width=1.8)
    c.rounded_rect(8.4, 1.6, 12.0, 5.2, 0.2, color="muted", width=1.2, dash="dashed")
    c.text((10.2, 3.4), "?", size="large")
