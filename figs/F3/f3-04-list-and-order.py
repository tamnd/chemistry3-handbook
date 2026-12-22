"""F3, Chapter 4, fig:tru-list-and-order. The 100 results of the rod, shuffled and then sorted by round."""

from _f3_04 import FIRST, LATER, READ, SECOND, deviation, mean, percent

from chb.figlib import FULL, figure

assert abs(mean(FIRST + SECOND) - 67.76) < 1e-9 and abs(deviation(FIRST + SECOND) - 3.04) < 0.005
W, H, STEP = 0.27, 0.34, 0.36


def heap(c, values, x0, y0, color):
    seen = {}
    for v in values:
        k = seen[v] = seen.get(v, -1) + 1
        x, y = x0 + (v - 61) * STEP, y0 + k * H
        c.path([(x - W / 2, y + 0.05), (x + W / 2, y + 0.05), (x + W / 2, y + H - 0.02), (x - W / 2, y + H - 0.02)], closed=True,
               color=color, fill=color, width=0.3)


def axis(c, x0, y0, numbers):
    c.segment((x0 - 0.2, y0), (x0 + 21.5 * STEP, y0), width=0.6)
    for k in range(62, 83, 4):
        x = x0 + (k - 61) * STEP
        c.segment((x, y0), (x, y0 - 0.1), width=0.6)
        if numbers:
            c.text((x, y0 - 0.38), percent(k), size="footnotesize", pos="center")


@figure("f3-04-list-and-order", size=(FULL, 2.6), kind="graph",
        alt="Left: one hundred small cards in one grey heap with a single hump between 0.062 and 0.082 percent, the mean at "
            "0.0678. Right: the same cards in two heaps, one above the other. The heap of the first round has its mean at "
            "0.0689, the heap of the second round at 0.0667, further to the left.")
def list_and_order(c):
    heap(c, FIRST + SECOND, 0, 0, "muted")
    axis(c, 0, 0, True)
    c.text((0.2, 6.0), "shuffled", pos="right", gap=0)
    for values, y0, colour, name in ((FIRST, 3.75, READ, "first round"), (SECOND, 0, LATER, "second round")):
        heap(c, values, 9.2, y0, colour)
        axis(c, 9.2, y0, y0 == 0)
        x = 9.2 + (mean(values) - 61) * STEP
        c.segment((x, y0), (x, y0 + 3.55), width=0.9, dash="dashed")
        c.text((9.2 + 21.5 * STEP, y0 + 2.2), name, pos="left", gap=0, color=colour)
        c.text((9.2 + 21.5 * STEP, y0 + 1.65), f"mean {mean(values) / 1000:.4f}", pos="left", gap=0, color=colour)
    c.text((8.4, -0.95), "magnesium found, in percent", pos="center")
