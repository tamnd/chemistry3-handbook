"""F2, Chapter 8, fig:dis-shake-and-vent. What a trained person does with a separating funnel, in six pictures."""

from _f2_08 import GOOD, PUSH, falling
from _f2_08_funnel import OIL, WET, beaker, funnel

from chb.figlib import FULL, figure

BOTH = [(60, WET), (45, OIL)]
MIX = [(105, "#C6D4C4")]
STEPS = ("fill, tap shut", "turn over, open", "tap shut, then shake", "turn over, open", "back in the ring, wait", "stopper off, run off")


@figure("f2-08-shake-and-vent", size=(FULL, 3.6), panels=6, cols=3, kind="story",
        alt="Six pictures of a separating funnel. It is filled with the tap shut. It lies turned over with its stem up, and the tap is open. With the tap shut it is shaken. It is turned over again, and gas "
            "leaves through the stem. It stands upright until there are two layers. The stopper is off, and the lower layer runs into a glass.")
def steps(*cs):
    for k, (c, name) in enumerate(zip(cs, STEPS, strict=True)):
        c.view(-11.5, 11.5, -7.6, 16.8)
        c.caption = name
        if k == 0:
            funnel(c, (0, 0), BOTH, stopper=False)
            c.arrow((0, 16.4), (0, 13.6), color="muted")
        if k in (1, 3):
            s = funnel(c, (0, -2.5), BOTH if k == 1 else MIX, turn=125, tap=True)
            e, d = s.end, s.P(0, -8.6)
            c.arrow(e, d, color=GOOD, width=1.6)
            c.text((d[0], d[1] + 0.2), "gas", pos="above", color=GOOD)
        if k == 2:
            s = funnel(c, (0, -2.5), MIX, turn=90)
            for x in (-5.0, 5.0):
                c.arrow((x, 11.4), (x + (3.2 if x > 0 else -3.2), 11.4), color=PUSH, width=1.4)
            c.segment((-5.0, 11.4), (5.0, 11.4), color=PUSH, width=1.4)
        if k == 4:
            funnel(c, (0, 0), BOTH)
        if k == 5:
            funnel(c, (0, 0), [(22, WET), (45, OIL)], stopper=False, tap=True)
            beaker(c, 0, -7.4, w=5.0, h=4.2, level=1.9, fill=WET)
            c.arrow((3.4, 15.0), (1.3, 13.6), color="muted")
            falling(c, (0, -5.35), r=0.22)
