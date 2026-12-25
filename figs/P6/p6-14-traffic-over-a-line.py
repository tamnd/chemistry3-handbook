"""P6, Chapter 14, fig:top-near-enough. Who crosses the line in the next second: one strip for each speed."""

from _p6_14 import BACK, ENERGY, FACTOR, FULL, GREY, MANY, SMALL, WAY, line, page, rect, walker, words

from chb.figlib import figure


@figure("p6-14-traffic-over-a-line", size=(FULL, 3.0), kind="drawing",
        alt="Three lanes that end at one red line. In each lane walkers stand on a scale of metres. The coloured strip in front of "
        "the line is 1, 2 and 3 metres long for the speeds 1, 2 and 3 metres in a second. Beside the lanes: 0.1, 0.2 and 0.3 "
        "people.")
def f(c):
    page(c, FULL, 3.0)
    one, end = 1.9, 9.6
    near = 0
    for i, (v, color) in enumerate(((1, WAY), (2, MANY), (3, FACTOR))):
        y = 5.6 - 1.75 * i
        rect(c, end - v * one, y - 0.1, end, y + 1.05, color=color, fill=color, k=0.80, width=0.8, layer=BACK)
        c.segment((1.9, y - 0.1), (end, y - 0.1), width=1.0)
        for x in ([2.6, 5.3, 8.6], [3.0, 5.0, 6.7, 9.0], [2.4, 4.6, 6.5, 8.2])[i]:
            inside = x > end - v * one
            walker(c, x, y - 0.05, 0.85, color=color, fast=0.5 + 0.35 * v, light=not inside)
        words(c, 0.2, y + 0.45, f"{v} m/s", pos="right", color=color)
        words(c, end + 0.4, y + 0.45, f"0.1 $\\times$ {v} = {0.1 * v:.1f}", pos="right", color=color)
        near += 0.1 * v
    assert abs(near - 0.6) < 1e-9
    line(c, (end, 1.6), (end, 7.0))
    for m in range(5):
        x = end - m * one
        c.segment((x, 1.5), (x, 1.35), width=0.8)
        words(c, x, 1.05, f"{m} m" if m else "line", size=SMALL, color=ENERGY if not m else "ink")
    words(c, end + 0.4, 1.05, "together 0.6", pos="right")
    words(c, 5.0, 0.4, "how far in front of the line", size=SMALL, color=GREY)
