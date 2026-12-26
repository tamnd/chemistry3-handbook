"""B1, Chapter 11, fig:lip-tails. Stearic and oleic acid as formulas, and four of each side by side."""

from _b1 import page
from _b1_11 import EDGE, GREY, TAIL, group, heading, say, stop, tint, twin, zigzag
from chb.figlib import FULL, figure

H = 3.05
B = 0.335


def acid(c, p, along, cis):
    """An acid with 18 carbon atoms. p is the carbon atom at the end of the tail, and the acid group comes last."""
    q = zigzag(p, along, 18, B, 1, cis)
    c.path(q[:-1], color=TAIL, width=1.4)
    if cis:
        twin(c, q[8], q[9], TAIL, 1.4, -1, 0.07)
    end, out = q[-2], q[-1]
    c.segment(end, stop(end, out), color="ink", width=1.0)
    group(c, out, "OH")
    u = (end - q[-3]) / B
    v = (out - end) / B
    o = end + 0.95 * B * (u - v)
    c.segment(end, stop(end, o), color="ink", width=1.0)
    twin(c, end, stop(end, o), "ink", 1.0, 1, 0.07)
    group(c, o, "O")


@figure("b1-11-tails-straight-and-bent", size=(FULL, H), kind="structure",
        alt="Left: stearic acid as a straight zigzag with 18 carbon atoms, and below it four straight bars that lie close together and fill a box. Right: oleic acid with a double bond in the middle and a bend there, and below it four bent bars that lie at different angles, with red gaps between them in the box.")
def f(c):
    page(c, FULL, H)
    heading(c, 3.25, 7.4, "stearic acid, 69 °C")
    heading(c, 10.1, 7.4, "oleic acid, 13 to 16 °C")
    acid(c, (0.35, 5.6), 0, ())
    acid(c, (7.5, 6.35), -30, (9,))
    say(c, 10.35, 4.75, "bend", EDGE)
    w = 10.6                                               # the width of a tail as a line, in points
    d = w * 2.54 / 72.27
    c.rounded_rect(0.75, 0.95, 5.75, 0.95 + 4 * d + 0.16, 0.08, color=GREY, width=0.8, fill="white")
    for k in range(4):
        y = 0.95 + 0.08 + d * (k + 0.5)
        c.path([(1.05, y), (5.45, y)], color=TAIL, width=w)
        c.path([(1.05, y), (5.45, y)], color=tint(TAIL, 0.6), width=w - 2)
    say(c, 3.25, 0.45, "four side by side", GREY)
    rise, arm, step = 0.45, 2.15, d + 0.03
    top = 0.95 + 0.1 + d + 4 * rise + 3 * step
    c.rounded_rect(7.6, 0.95, 12.6, top, 0.08, color=GREY, width=0.8, fill=tint(EDGE, 0.8))
    y = top - 0.05 - d / 2                                 # the middle of the first tail, which points up
    for k in range(4):
        s = 1 if k % 2 == 0 else -1
        ends = y - rise if s > 0 else y
        q = [(10.1 - arm, ends), (10.1, ends + s * rise), (10.1 + arm, ends)]
        c.path(q, color=TAIL, width=w)
        c.path(q, color=tint(TAIL, 0.6), width=w - 2)
        y = min(p[1] for p in q) - step
    say(c, 10.1, 0.45, "four side by side, with gaps", GREY)
