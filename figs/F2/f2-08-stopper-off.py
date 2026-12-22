"""F2, Chapter 8, fig:dis-stopper-off. With the stopper on, the air holds the liquid up from below."""

from _f2_08 import PUSH, note, tint
from _f2_08_funnel import OIL, WATER, WET, beaker, funnel

from chb.figlib import WIDE, figure


@figure("f2-08-stopper-off", size=(WIDE, 2.7), panels=2, kind="apparatus",
        alt="Two separating funnels with an open tap. On the left the stopper is on, the stem is full, and nothing runs. An arrow shows the air that presses from below. "
            "On the right the stopper is off, the air also presses from above, and the lower layer runs into the glass.")
def off(*cs):
    for k, c in enumerate(cs):
        c.view(-7.5, 9.5, -10.4, 18.4)
        c.caption = ("nothing runs", "it runs")[k]
        s = funnel(c, (0, 0), [(60, WET), (50, OIL)] if k == 0 else [(40, WET), (50, OIL)], stopper=k == 0, tap=True, full=True)
        beaker(c, 0, -10.0, w=5.4, h=4.4, level=0 if k == 0 else 1.6)
        if k == 0:
            c.arrow((0, -8.2), (0, -5.4), color=PUSH, width=1.6)
            note(c, (3.6, -4.6), "air", (0.2, -7.0), color=PUSH)
            note(c, (4.4, 13.2), "less air", (0.8, 11.2))
        else:
            c.segment((0, -5.0), (0, -8.4), color=tint(WATER, 0.45), width=3.0)
            c.arrow((0, 17.6), (0, 14.2), color=PUSH, width=1.6)
            c.text((0.3, 16.6), "air", pos="right", color=PUSH)
        assert s.levels[1] < 11
