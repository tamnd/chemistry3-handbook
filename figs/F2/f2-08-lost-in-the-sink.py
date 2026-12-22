"""F2, Chapter 8, fig:dis-lost. A story in three pictures: the layer that was thrown away too early."""

from _f2_08 import GOOD, PUSH, STEEL, tint
from _f2_08_funnel import LIGHT, OIL, WATER, WET, funnel

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-08-lost-in-the-sink", size=(FULL, 2.2), panels=3, kind="story",
        alt="Three pictures. First a separating funnel with a small lower layer and a large upper one. Then the lower layer goes into a waste can. In the third the flask of the upper layer has been dried, "
            "and its floor is empty.")
def lost(*cs):
    for k, (c, name) in enumerate(zip(cs, ("11:30", "11:40", "16:00"), strict=True)):
        c.view(-8, 11.2, -5.6, 15.2)
        c.caption = name
        if k == 0:
            funnel(c, (0, 0), [(35, OIL), (90, WET)])
        if k == 1:
            c.path([(-3.2, -5.3), (3.2, -5.3), (3.2, 2.4), (-3.2, 2.4)], closed=True, fill=tint(STEEL, 0.6), width=1.0)
            c.text((0, -1.6), "waste", gap=0)
            c.path([(-1.4, 2.4), (-0.7, 3.4), (0.7, 3.4), (1.4, 2.4)], width=1.0)
            c.path([(4.8, 9.2), (1.6, 8.0), (0.3, 6.4), (0.1, 3.4)], smooth=True, color=LIGHT, width=2.6)
            c.path([(4.8, 9.2), (9.5, 7.49), (10.12, 9.2)], closed=True, color=None, fill=OIL)
            c.path([(4.8, 9.2), (9.5, 7.49), (10.73, 10.87), (6.03, 12.58)], width=1.0)
        if k == 2:
            ch.glass.conical_flask(c, (0, -5.2), 250)
            c.text((0, 9.2), "0.00 g", color=PUSH, gap=0)
