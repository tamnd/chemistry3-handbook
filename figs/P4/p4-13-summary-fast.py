"""P4, Chapter 13, fig:jum-summary. Four ways to be fast."""

from _p4_13 import FORMED, FULL, HIDDEN, LIGHT, PUSH, USED, bulb, card, fade, lines, math, page, tint, tube, way, frame

from chb.figlib import figure


@figure("p4-13-summary-fast", size=(FULL, 2.75), kind="drawing",
        alt="Four cards. A tube with a colour that fades: mixing starts it, the length is the clock, from 1 millisecond. A curve that goes home: a push starts it, electronics are the clock, from 1 microsecond or less. Two lamps: "
            "the first flash starts it, the delay is the clock, from 10 microseconds. A mirror on a rail: a flash starts it, a way of light is the clock, from 10 femtoseconds.")
def four(c):
    page(c, FULL, 2.75)
    heads = (("stream", "start: mixing", "clock: a length", "from 1 ms"), ("push", "start: a push", "clock: electronics", "below 1 µs"), ("two lamps", "start: a flash", "clock: a delay", "from 10 µs"),
             ("mirror", "start: a flash", "clock: a way of light", "from 10 fs"))
    for i, (head, a, b, d) in enumerate(heads):
        x0 = 0.03 + 3.37 * i
        card(c, x0, 0.1, x0 + 3.27, 6.0)
        c.text((x0 + 1.63, 6.35), head, pos="center", color=PUSH)
        lines(c, x0 + 1.63, 2.1, a, b, step=0.55)
        c.text((x0 + 1.63, 0.65), d, pos="center", color=HIDDEN)
    fade(c, 0.4, 2.9, 4.3, 0.33, HIDDEN, lambda u: math.exp(-2.5 * u))
    tube(c, 0.4, 2.9, 4.3, 0.33)
    for k in range(5):
        c.segment((0.6 + 0.5 * k, 3.97), (0.6 + 0.5 * k, 3.75), width=0.9)
    f = frame(c, (-1, 4), (0, 1), (3.85, 3.2, 6.1, 5.2))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
    f.curve(lambda t: 0.8 * math.exp(-t), 0, 4, color=USED, width=2.0)
    way(c, tuple(f(0, 0.03)), tuple(f(0, 0.8)), color=PUSH, width=1.7)
    bulb(c, 7.65, 4.3, 0.33, PUSH)
    bulb(c, 9.3, 4.3, 0.25, LIGHT)
    way(c, (8.3, 4.3), (8.8, 4.3), width=1.0)
    a, b, x = 4.75, 3.95, 12.0
    c.path([(10.5, a), (x, a), (x, b), (10.5, b)], color=LIGHT, width=1.8, arrow="->")
    c.segment((x - 0.27, a + 0.27), (x + 0.27, a - 0.27), width=2.2)
    c.segment((x + 0.27, b + 0.27), (x - 0.27, b - 0.27), width=2.2)
    c.path([(x + 0.35, 4.35), (x + 1.1, 4.35)], color=HIDDEN, width=1.4, arrow="<->")
