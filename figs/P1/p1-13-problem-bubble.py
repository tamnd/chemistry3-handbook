"""P1, Chapter 13, fig:gas-problem-bubble. A bubble that leaves a diver at 20 m. Its size at the top is the question."""

from _p1_13 import AIR, MARK

from chb.figlib import BACK, FULL, figure, tint

DEEP = 20


@figure("p1-13-problem-bubble", size=(0.62 * FULL, 2.3), kind="drawing",
        alt="A section of a lake with a depth scale from 0 to 20 m. At 20 m, in water of 8 degrees Celsius, is a small bubble. "
            "A dashed line leads up from it to a question mark under the surface, where the water has 20 degrees.")
def bubble(c):
    k = 0.5                                             # one metre
    c.polygon([(0, -DEEP * k - 1.2), (15, -DEEP * k - 1.2), (15, 0), (0, 0)], color=None, fill=tint(AIR, 0.88), layer=BACK)
    c.segment((0, 0), (15, 0), color=AIR, width=1.2)
    for d in (0, 5, 10, 15, 20):
        c.segment((0, -d * k), (0.35, -d * k), width=0.7)
        c.text((-0.3, -d * k), f"{d} m" if d else "0", pos="left")
    c.segment((0, 0), (0, -DEEP * k - 1.2), width=0.7)
    c.circle((7, -DEEP * k), 0.34, color=AIR, fill="white", width=1.3)
    c.segment((7, -DEEP * k + 0.7), (7, -2.0), color=MARK, width=0.8, dash="dashed")
    c.text((7, -1.1), "?", color=MARK)
    c.text((8.0, -DEEP * k), "8 °C", pos="right")
    c.text((8.0, -1.1), "20 °C", pos="right")
    c.text((14.7, 0.8), "air, 101.3 kPa", pos="left")
