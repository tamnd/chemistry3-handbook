"""P3, Chapter 7, fig:pot-nerve-wall. The wall of a nerve cell with sodium and potassium, two doors and a pump."""

from _p3 import page
from _p3_07 import MATTER, tint, words

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib import particles as pt

COLOURS = "real"
NA, K, WALL = "#7C3AED", "#0F766E", "#D9C7A3"
OUTSIDE, INSIDE = {"Na": 12, "K": 1}, {"Na": 1, "K": 12}


@figure("p3-07-nerve-wall", size=(FULL, 3.3), kind="particles",
        alt="A band of wall between the outside of a cell, above, with twelve sodium ions and one potassium ion, and the inside, "
            "below, with twelve potassium ions and one sodium ion. Sodium comes in through one door and potassium goes out "
            "through another. A pump carries sodium out and potassium in. The outside is marked plus and the inside minus.")
def nerve(c):
    page(c, FULL, 3.3)
    a, b = 3.6, 4.85                                           # the wall
    c.path([(0.2, a), (13.2, a), (13.2, b), (0.2, b)], closed=True, color=None, fill=tint(WALL, 0.8), layer=BACK)
    c.segment((0.2, a), (13.2, a), color="#8A7650", width=1.0)
    c.segment((0.2, b), (13.2, b), color="#8A7650", width=1.0)

    def ions(what, box, seed):
        bodies = [[(0.24, 0.0, 0.0)] for _ in range(sum(what.values()))]
        names = [s for s, n in what.items() for _ in range(n)]
        for s, p in zip(names, pt.scatter(bodies, box, seed=seed, gap=0.2), strict=True):
            dot(s, p[0], p[1])

    def dot(s, x, y):
        colour = NA if s == "Na" else K
        c.circle((x, y), 0.24, color=colour, width=0.9, fill=tint(colour, 0.55 if s == "Na" else 0.8))
        c.text((x, y), "Na" if s == "Na" else "K", size="scriptsize")

    ions(OUTSIDE, (0.4, 5.75, 11.3, 7.55), 4)
    ions(INSIDE, (0.4, 0.75, 11.3, 2.75), 9)
    words(c, (12.35, 7.0), "outside")
    words(c, (12.35, 1.6), "inside")
    c.text((12.35, 5.25), "$+$")
    c.text((12.35, 3.2), "$-$")
    for x, colour, name, up in ((2.4, NA, "sodium door", False), (5.6, K, "potassium door", True)):
        c.path([(x - 0.2, a), (x + 0.2, a), (x + 0.2, b), (x - 0.2, b)], closed=True, color=None, fill="white", layer=BACK)
        for s in (-1, 1):
            c.rounded_rect(x + s * 0.38 - 0.18, a - 0.1, x + s * 0.38 + 0.18, b + 0.1, 0.12, color=colour, width=0.9, fill=tint(colour, 0.5))
        c.arrow((x, a - 0.45 if up else b + 0.45), (x, b + 0.45 if up else a - 0.45), color=colour, width=1.7, layer=MARK)
        words(c, (x + 0.7, (a + b) / 2), name, pos="right", size="footnotesize", gap=0)
    x = 10.0
    c.circle((x, (a + b) / 2), 0.82, color=MATTER, width=1.1, fill=tint(MATTER, 0.35))
    words(c, (x, (a + b) / 2), "pump")
    c.arrow((x - 1.05, a - 0.4), (x - 1.05, b + 0.5), color=NA, width=1.7, layer=MARK)
    c.arrow((x + 1.05, b + 0.5), (x + 1.05, a - 0.4), color=K, width=1.7, layer=MARK)
    words(c, (x + 1.3, (a + b) / 2), "with a drive", pos="right", size="footnotesize", gap=0)
    pt.not_to_scale(c, (12.35, 0.3))
