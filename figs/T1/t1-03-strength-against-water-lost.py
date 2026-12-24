"""T1, Chapter 3, Section 3. The share of sugar against the water that has left. Moves in the web version."""

from _t1 import SUGAR, page, words
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 2.7
share = lambda m: 100 * 150 / (1000 - m)
assert [f"{share(m):.1f}" for m in (0, 100, 200, 500, 700)] == ["15.0", "16.7", "18.8", "30.0", "50.0"] and round(share(769.2)) == 65


@figure("t1-03-strength-against-water-lost", size=(FULL, H), kind="graph",
        alt="A curve of the percentage of sugar against the water that has left, for 1000 kilograms of juice. It starts at 15 percent, is still at 16.7 after 100 kilograms and at 30 after 500, then bends up: 50 at 700 and 65 at 769. A dashed end goes on to 100 percent at 850 kilograms, where no water is left.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.25, 12.4, 5.95), (0, 870), (0, 100), range(0, 900, 100), (0, 20, 40, 60, 80, 100), "water that has left, in kg", "sugar in percent", grid=True)
    c.path([at(769.2 * k / 200, share(769.2 * k / 200)) for k in range(201)], color=SUGAR, width=2.4)
    c.path([at(769.2 + 80.8 * k / 60, share(769.2 + 80.8 * k / 60)) for k in range(61)], color=SUGAR, width=1.3, dash="dashed")
    for m, dx, dy, pos in ((0, 0.1, 0.36, "right"), (100, 0.15, 0.35, "center"), (500, -0.1, 0.35, "center"), (700, -0.15, 0.12, "left"), (769.2, -0.15, 0.1, "left")):
        p = at(m, share(m))
        c.circle(p, 0.09, color=SUGAR, width=1.2, fill="white")
        words(c, p[0] + dx, p[1] + dy, f"{share(m):.1f}" if m not in (0, 500, 700, 769.2) else str(round(share(m))), pos=pos)
    words(c, *at(520, 88), "at the end each kilogram counts", colour="mutedtext")
