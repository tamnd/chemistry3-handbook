"""F7, Chapter 13, fig:wlp-check-eight. A floor of octagons and squares with the points A and B."""

from _f7_13 import STEP, WIDTH8, floor, page

from chb.figlib import FULL, figure


@figure("f7-13-check-order-eight", size=(FULL, 2.1), kind="drawing",
        alt="A floor of white octagons with small grey squares between them. The point A is marked in the middle of an octagon, and the point B in the middle of a square.")
def f(c):
    page(c, FULL, 2.1)
    a, o = 0.92, (3.0, 1.45)
    floor(c, "octagons", (0.15, 0.15, 13.3, 5.2), a, origin=o, width=1.0)
    w = a * WIDTH8
    for name, x, y in (("A", o[0] + w, o[1] + w), ("B", o[0] + 2.5 * w, o[1] + 0.5 * w)):
        c.circle((x, y), 0.09, color="white", fill=STEP, width=0.8)
        c.text((x + (0.3 if name == "A" else 0.62), y + (0.28 if name == "A" else 0.5)), name)
