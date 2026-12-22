"""F2, Chapter 9, fig:tlc-five-bad-plates. A good plate and five bad ones."""

from _f2_09_plate import GLOW, PENCIL, SHADE, page, plate, shadow
from _f2_09_plate import mix as blend

from chb.figlib import FULL, figure

K = 0.056


def smear(c, p, x, top, low, r, dark=0.75):
    """A spot whose tail reaches from top down to low."""
    n = 26
    for i in range(n):
        u = i / (n - 1)
        q = p(x, low + (top - low) * u)
        c.circle(q, K * r * (0.55 + 0.45 * u), fill=blend(GLOW, SHADE, dark * (0.12 + 0.75 * u * u)), color=None)


@figure("f2-09-five-bad-plates", size=(FULL, 2.45), kind="apparatus",
        alt="Six plates with two lanes. Good: round spots at two heights. 1: large dark spots with long tails. 2: stripes from the start line up to the middle. 3: the front runs aslant, and equal spots stand at different heights. "
            "4: no spots at all. 5: the front has stopped low.")
def five_bad_plates(c):
    page(c, FULL, 2.45)
    names = ("good", "1", "2", "3", "4", "5")
    for i, name in enumerate(names):
        at = (0.18 + 2.23 * i, 1.0)
        two = {"w": 34, "lanes": (10, 24), "names": ("", "")}
        if name == "good":
            plate(c, at, K, spots=[(10, 36), (24, 36), (24, 15)], **two)
        elif name == "1":
            p = plate(c, at, K, **two)
            for x in (10, 24):
                smear(c, p, x, 36, 8, 5.6, 1.0)
                shadow(c, p(x, 38), K * 5.8, 1.0)
        elif name == "2":
            p = plate(c, at, K, **two)
            for x in (10, 24):
                smear(c, p, x, 27, 1, 2.6, 0.62)
        elif name == "3":
            p = plate(c, at, K, mark=False, **two)
            c.segment(p(2, 38), p(32, 60), color=PENCIL, width=0.9)
            shadow(c, p(10, 0.69 * 43.9), K * 2.9)
            shadow(c, p(24, 0.69 * 54.1), K * 2.9)
        elif name == "4":
            plate(c, at, K, **two)
        else:
            plate(c, at, K, front=24, spots=[(10, 15), (24, 15), (24, 5)], **two)
        c.text((at[0] + 17 * K, 0.6), name, gap=0)
