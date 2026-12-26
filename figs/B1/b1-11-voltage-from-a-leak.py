"""B1, Chapter 11, fig:lip-voltage. Three moments of a sheet with channels for K+ only."""

from _b1 import page
from _b1_11 import EDGE, GREY, ION, PROTEIN, SEA, TAIL, arrow, heading, say, sheet, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.1
Y, HALF = 4.35, 0.62
IN = ((0.45, 1.6), (0.95, 2.2), (1.45, 1.55), (1.95, 2.15), (2.45, 1.6), (2.95, 2.2), (3.45, 1.6), (3.9, 2.15))


def ion(c, p):
    c.circle(p, 0.17, color=ION, width=1.0, fill=tint(ION, 0.72))
    c.segment((p[0] - 0.09, p[1]), (p[0] + 0.09, p[1]), color=ION, width=1.2)
    c.segment((p[0], p[1] - 0.09), (p[0], p[1] + 0.09), color=ION, width=1.2)


def lone(c, p):
    c.circle(p, 0.17, color=EDGE, width=1.0, fill=tint(EDGE, 0.78))
    c.segment((p[0] - 0.09, p[1]), (p[0] + 0.09, p[1]), color=EDGE, width=1.2)


@figure("b1-11-voltage-from-a-leak", size=(FULL, H), kind="drawing",
        alt="Three pictures of a sheet with one channel, outside above and inside below. First: eight potassium ions inside, one outside, 0 millivolts. Second: two ions have gone out and stay close to the sheet, two minus signs are left inside close to the sheet, and the arrow out is longer than the arrow in. Third: four plus outside, four minus inside, two arrows of the same length, minus 86 millivolts.")
def f(c):
    page(c, FULL, H)
    for k, (name, words, out, back) in enumerate((("at first", "0 mV", 1.7, 0), ("a moment later", "the inside gets negative", 1.7, 0.9), ("at rest", "$-$86 mV", 1.3, 1.3))):
        x0 = 0.1 + 4.5 * k
        mid = x0 + 2.13
        c.polygon([(x0, 1.15), (x0 + 4.26, 1.15), (x0 + 4.26, 7.0), (x0, 7.0)], color=None, fill=SEA, layer=FILL)
        c.polygon([(x0, Y - HALF), (x0 + 4.26, Y - HALF), (x0 + 4.26, Y + HALF), (x0, Y + HALF)], color=None, fill=tint(TAIL, 0.86))
        for a, b, s in ((x0 + 0.2, mid - 0.95, k), (mid + 0.95, x0 + 4.06, k + 5)):
            sheet(c, a, b, Y, half=HALF, step=0.3, r=0.11, soft=0.02, seed=s, width=1.0, jitter=0.01)
        c.polygon([(mid - 0.75, Y - 0.85), (mid + 0.75, Y - 0.85), (mid + 0.75, Y + 0.85), (mid - 0.75, Y + 0.85)], color=None, fill=SEA)
        for s in (1, -1):
            c.polygon([(mid + s * 0.75, Y + 0.85), (mid + s * 0.42, Y + 0.85), (mid + s * 0.42, Y - 0.85), (mid + s * 0.75, Y - 0.85)], color=PROTEIN, width=1.1, fill=tint(PROTEIN, 0.65))
        heading(c, mid, 7.4, name)
        say(c, mid, 0.7, words, "ink")
        ion(c, (x0 + 3.5, 6.45))
        gone = (0, 2, 4)[k]
        for q in IN[: 8 - gone]:
            ion(c, (x0 + q[0], q[1] + 0.05))
        for j in range(gone):
            x = (x0 + 1.05, x0 + 3.2, x0 + 0.5, x0 + 3.75)[j]
            ion(c, (x, Y + HALF + 0.38))
            lone(c, (x, Y - HALF - 0.38))
        dx = 0.17 if back else 0
        arrow(c, (mid - dx, Y - out / 2), (mid - dx, Y + out / 2 + 0.3), ION, 1.8)
        if back:
            arrow(c, (mid + dx, Y + back / 2 + (0.3 if k == 2 else 0)), (mid + dx, Y - back / 2), ION, 1.8)
    say(c, 0.25, 6.65, "outside", GREY, "right")
    say(c, 0.25, 3.05, "inside", GREY, "right")
