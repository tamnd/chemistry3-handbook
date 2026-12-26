"""O3, Chapter 5, fig:hid-in-large-excess. The start, the middle and the end of a run with eighty B for four A."""

from _o3 import GREY, STRUT
from _o3_05 import a_ball, b_ball, math, page, product, spread

from chb.figlib import FULL, figure


@figure("o3-05-in-large-excess", size=(FULL, 1.95), kind="particles",
        alt="Three boxes. The number of dark circles A falls from 4 to 2 to 0. The number of open circles B goes from 80 to 78 to 76.")
def views(c):
    page(c, FULL, 1.95)
    for k, (title, a, b) in enumerate((("start", 4, 80), ("middle", 2, 78), ("end", 0, 76))):
        x0 = 0.25 + 4.4 * k
        c.rounded_rect(x0, 1.2, x0 + 4.1, 4.4, 0.06, color=GREY, width=0.9)
        c.text((x0 + 2.05, 4.68), STRUT + title)
        made = 4 - a
        places = spread(84, (x0 + 0.2, 1.4, x0 + 3.9, 4.2), 0.277, seed=5 + k)
        # the A and the products take places far from each other
        far = [places[0]]
        while len(far) < 4:
            far.append(max(places, key=lambda p: min(math.dist(p, q) for q in far)))
        rest = [p for p in places if p not in far]
        for p in far[:a]:
            a_ball(c, *p, 0.13)
        for p in far[a:]:
            product(c, *p, 0.095)
        gone = [q for f in far[a:] for q in sorted(rest, key=lambda p: math.dist(p, f))[:1]]
        for p in [q for q in rest if q not in gone][:b]:
            b_ball(c, *p, 0.10)
        c.text((x0 + 2.05, 0.85), STRUT + f"A: {a}, B: {b}")
        assert made + a == 4 and len(rest) - len(gone) >= b
    a_ball(c, 2.6, 0.28, 0.13)
    c.text((2.8, 0.28), STRUT + "A", pos="right")
    b_ball(c, 5.3, 0.28, 0.10)
    c.text((5.5, 0.28), STRUT + "B, in large excess", pos="right")
    product(c, 10.3, 0.28, 0.095)
    c.text((10.65, 0.28), STRUT + "product", pos="right")
