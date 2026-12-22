"""F2, Chapter 3, fig:eha-thickness-squared. The square law, with the measured mean for two layers of four nitrile gloves (Takaku-Pugh and Que Hee, 2020)."""

from _f2_03 import GLOVE, LIQUID

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MEAN, U = 4.0, 0.8


@figure("f2-03-thickness-squared", size=(WIDE, 2.5), kind="graph", aspect="auto",
        alt="A curve through 1 at thickness 1, 4 at thickness 2 and 9 at thickness 3. A dashed straight line gives only 2 and 3. A point with a bar at thickness 2 "
            "stands on the curve: 4.0 with an uncertainty of 0.8. A small mark shows that the time is 0.64 at thickness 0.8.")
def squared(c):
    f = ph.Frame(c, (0, 3.2), (0, 10))
    f.axes(r"\text{thickness, one layer} = 1", r"\text{time}", xticks=[1, 2, 3], yticks=[1, 4, 9], over=(0.12, 0.12))
    f.curve(lambda x: x * x, 0, 3.1, color=GLOVE)
    c.path([f(0, 0), f(3.1, 3.1)], color="muted", width=0.9, dash="dashed")
    c.text(f(3.15, 0.5), "if time went like thickness", pos="left", gap=0, color="muted", size="small")
    c.segment(f(2, MEAN - U), f(2, MEAN + U), color=LIQUID, width=1.4)
    for y in (MEAN - U, MEAN + U):
        c.segment(f(1.95, y), f(2.05, y), color=LIQUID, width=1.4)
    c.point(f(2, MEAN), color=LIQUID, r=3.0)
    c.text(f(2, MEAN), r"two layers, 4.0 $\pm$ 0.8", pos="left", gap=9, color=LIQUID)
    c.point(f(0.8, 0.64), color=GLOVE, r=2.4)
    c.path([f(0.8, 0.85), f(0.55, 2.3)], color="muted", width=0.6)
    c.text(f(0.55, 2.3), "stretched to 0.8", pos="above", gap=2, size="small")
