"""F2, Chapter 8, fig:dis-one-drop-tells. One drop of water finds the layer of water."""

from _f2_05 import dropper
from _f2_08 import WATER, falling
from _f2_08_funnel import beaker

from chb.figlib import WIDE, figure

PLAIN = "#DDDCD2"                       # both layers have no colour; the picture gives no help


@figure("f2-08-one-drop-tells", size=(WIDE, 2.4), panels=2, kind="apparatus",
        alt="Two glasses, each with two layers without a colour, and a dropper over them. On the left the drop falls through the upper layer as a round ball and joins the lower one. "
            "On the right the drop is gone as soon as it touches the upper layer.")
def drop(*cs):
    for k, c in enumerate(cs):
        c.view(-4.4, 4.4, -0.4, 12.4)
        c.caption = ("water is below", "water is above")[k]
        c.path([(-2.6, 0), (2.6, 0), (2.6, 2.6), (-2.6, 2.6)], closed=True, color=None, fill="#EEF1F4")
        c.path([(-2.6, 2.6), (2.6, 2.6), (2.6, 5.2), (-2.6, 5.2)], closed=True, color=None, fill=PLAIN)
        c.segment((-2.6, 2.6), (2.6, 2.6), color="muted", width=0.8)
        beaker(c, 0, 0, w=5.2, h=6.4)
        c.segment((-2.6, 5.2), (2.6, 5.2), color="muted", width=0.8)
        dropper(c, (0, 7.6))
        falling(c, (0, 6.5), r=0.24)
        if k == 0:
            for y in (4.5, 3.6):
                c.circle((0, y), 0.26, fill=WATER, color=WATER)
            c.path([(-0.9, 2.45), (-0.3, 2.3), (0.3, 2.3), (0.9, 2.45)], smooth=True, color=WATER, width=1.0)
        else:
            for r in (0.35, 0.8, 1.3):
                c.path([(-r, 5.12), (-0.6 * r, 5.12 - 0.32 * r), (0, 5.12 - 0.46 * r), (0.6 * r, 5.12 - 0.32 * r), (r, 5.12)], smooth=True, color=WATER, width=0.9)
