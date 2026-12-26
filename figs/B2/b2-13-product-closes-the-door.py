"""B2, Chapter 13, product closes the door."""

from _b2_13 import CLOSED, SWEET, blunt, enzyme, page, tint, words

from chb.figlib import FULL, figure

H = 2.2


@figure("b2-13-product-closes-the-door", size=(FULL, H), kind="mechanism",
        alt="A road of four steps from a start S over a, b and c to the product P. A round enzyme stands at each step. From P a red line runs back over the road and ends blunt at a second place on top of the first enzyme.")
def f(c):
    page(c, FULL, H)
    names = ("S", "a", "b", "c", "P")
    xs = [0.8 + 2.95 * k for k in range(5)]
    for k, (x, t) in enumerate(zip(xs, names, strict=True)):
        c.circle((x, 1.7), 0.42, fill=tint(CLOSED if t == "P" else SWEET, 0.55), color=CLOSED if t == "P" else "ink", width=1.2)
        words(c, x, 1.7, t)
        if k < 4:
            c.arrow((x + 0.5, 1.7), (xs[k + 1] - 0.5, 1.7), width=1.6)
            enzyme(c, x + 1.47, 2.75, 0.5, second=True if k == 0 else None, ink=CLOSED)
            words(c, x + 1.47, 2.75, str(k + 1))
            c.segment((x + 1.47, 2.22), (x + 1.47, 1.8), color="#0E7490", width=1.0, dash="dashed")
    c.path([(xs[4], 2.2), (xs[4], 4.6), (xs[0] + 1.47, 4.6)], color=CLOSED, width=1.8)
    blunt(c, (xs[0] + 1.47, 4.6), (xs[0] + 1.47, 3.5))
    words(c, 7.4, 5.0, "much P closes step 1", CLOSED)
    words(c, xs[0], 0.85, "start")
    words(c, xs[4] - 0.1, 0.85, "product")
