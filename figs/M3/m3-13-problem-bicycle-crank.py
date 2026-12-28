"""M3, Chapter 13. A bicycle crank from the side with two scratches of the same depth."""

import math

from _m3 import BACK, CRACK, FILL, GREY, LINE, MAIN, MARK, PULL, arrow, page, rect, says, words

from chb.figlib import FULL, figure


@figure("m3-13-problem-bicycle-crank", size=(FULL, 2.9), kind="drawing",
        alt="A bicycle crank seen from the side. On the left it sits on the axle in front of the chain wheel, on the right is the "
            "pedal, and an arrow shows the push down on the pedal. On the broad side of the arm are two short scratches of the same "
            "length. One runs along the arm, the other runs across it.")
def views(c):
    page(c, FULL, 2.9)
    Y, A0, P0 = 3.9, 3.3, 10.6
    for k in range(40):
        a = 2 * math.pi * k / 40
        c.path([(A0 + 2.28 * math.cos(a - 0.05), Y + 2.28 * math.sin(a - 0.05)), (A0 + 2.45 * math.cos(a), Y + 2.45 * math.sin(a)), (A0 + 2.28 * math.cos(a + 0.05), Y + 2.28 * math.sin(a + 0.05))], color=GREY, width=1.0, layer=BACK)
    c.circle((A0, Y), 2.28, fill="#F3F4F6", color=GREY, width=1.2, layer=BACK)
    c.circle((A0, Y), 1.75, fill="#ffffff", color=GREY, width=1.0, layer=BACK)
    arm = []
    for i in range(61):
        a = math.radians(50 + 260 * i / 60)
        arm.append((A0 + 0.72 * math.cos(a), Y + 0.72 * math.sin(a)))
    for i in range(61):
        a = math.radians(-125 + 250 * i / 60)
        arm.append((P0 + 0.5 * math.cos(a), Y + 0.5 * math.sin(a)))
    c.path(arm, closed=True, color=LINE, width=1.4, fill="#CBD5E1", layer=FILL)
    c.circle((A0, Y), 0.3, fill="#4B5563", color=LINE, width=1.0, layer=MAIN)
    rect(c, P0 - 0.95, Y - 0.2, P0 + 0.95, Y + 0.2, colour=LINE, fill="#4B5563")
    c.circle((P0, Y), 0.16, fill="#E5E7EB", color=LINE, width=0.9, layer=MARK)
    c.segment((6.2, Y + 0.12), (7.0, Y + 0.12), color=CRACK, width=1.8, layer=MARK)
    c.segment((8.1, Y - 0.25), (8.1, Y + 0.4), color=CRACK, width=1.8, layer=MARK)
    arrow(c, P0, Y + 1.75, P0, Y + 0.45)
    words(c, P0 + 0.25, Y + 1.45, "push", pos="right", colour=PULL)
    words(c, P0, Y - 0.85, "pedal")
    words(c, A0, Y - 1.1, "axle")
    words(c, 6.6, Y + 1.0, "along", colour=CRACK)
    words(c, 8.1, Y + 1.0, "across", colour=CRACK)
    words(c, 8.1, Y - 1.65, "two scratches of the same depth", colour=CRACK)
    words(c, 5.0, 0.95, "chain wheel", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "drawn")
