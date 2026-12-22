"""F2, Chapter 8, fig:dis-problem-still. A still on paper with two faults: the end dips into the liquid of a closed receiver, and the bulb hangs in the flask."""

from _f2_08 import BOTTOM, STEEL, WATER, still

from chb.figlib import WIDE, figure


@figure("f2-08-problem-still-plan", size=(WIDE, 3.4), kind="apparatus",
        alt="A still with flask, still head, condenser and receiver. A long tube goes from the end of the condenser through a stopper to the floor of the receiver, under the liquid. "
            "The thermometer reaches down into the liquid of the flask.")
def plan(c):
    c.view(-12.0, 25.5, BOTTOM - 0.4, 23.0)
    s = still(c, colour=WATER, strength=0.25, drop=False, collected=45)
    x, y = s.end
    low = y - 6.6
    for m in (-1, 1):
        c.path([(x + m * 1.3, y + 0.6), (x + m * 0.55, y + 0.6), (x + m * 0.55, y + 2.4), (x + m * 1.5, y + 2.4)], closed=True, fill=STEEL, width=0.6)
        c.segment((x + m * 0.32, y + 0.3), (x + m * 0.32, low + 0.9), width=0.9)
    jx = s.joint[0]
    c.rounded_rect(jx - 0.62, 12.8, jx + 0.62, 15.1, 0.1, fill="white", color="white")
    c.path([(jx - 0.3, 15.35), (jx + 0.3, 15.35), (jx + 0.3, 1.9), (jx - 0.3, 1.9)], closed=True, color=None, fill="white")
    for m in (-0.3, 0.3):
        c.segment((jx + m, 15.35), (jx + m, 1.9), width=0.7)
    c.segment((jx, 15.35), (jx, 1.7), color="#C2183C", width=1.0)
    c.circle((jx, 1.6), 0.48, fill="#C2183C", width=0.5)
