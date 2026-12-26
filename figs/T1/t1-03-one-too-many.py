"""T1, Chapter 3, Section 4. Two readings meet in a point, three readings make a small triangle."""

from _t1 import GREY, MASS, SUGAR, WATER, page, tint, words
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 2.95
LINES = ((lambda x: 100 - x, MASS, "100 kg in all"), (lambda x: 50 - x / 3, SUGAR, "30 kg of sugar"), (lambda x: 180 - 2 * x, WATER, "72 kg of water"))
CORNERS = ((75, 25), (80, 20), (78, 24))
for (x, y), out in zip(CORNERS, (2, 1, 0)):
    assert all(abs(f(x) - y) < 1e-9 for k, (f, _, _) in enumerate(LINES) if k != out)
    assert abs((x + y - 100) * (0.2 * x + 0.6 * y - 30) * (0.8 * x + 0.4 * y - 72)) < 1e-9


@figure("t1-03-one-too-many", size=(FULL, H), kind="graph",
        alt="A graph with the kilograms of the weak syrup along the page, from 72 to 84, and the kilograms of the strong syrup upwards, from 16 to 30. Three straight lines: 100 kg in all, 30 kg of sugar, 72 kg of water. They do not meet in one point but in three: 75 and 25, 80 and 20, 78 and 24. The small triangle between these points is grey.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.35, 9.2, 6.4), (72, 84), (16, 30), range(72, 85, 2), range(16, 31, 2), "weak syrup in kg", "strong syrup in kg", grid=True)
    c.path([at(*p) for p in CORNERS], closed=True, color=None, fill=tint(GREY, 0.45), layer=0)
    ends = ((72, 84), (72, 84), (75, 82))
    for (f, colour, text), (a, b) in zip(LINES, ends):
        c.path([at(a, f(a)), at(b, f(b))], color=colour, width=2.0)
    words(c, *at(84.2, 17.0), LINES[0][2], pos="right", colour=MASS)
    words(c, *at(84.2, 22.1), LINES[1][2], pos="right", colour=SUGAR)
    words(c, *at(75.4, 29.4), LINES[2][2], pos="right", colour=WATER)
    for (x, y), pos, dx, dy in zip(CORNERS, ("center", "center", "center"), (-0.55, -0.75, 0.95), (-0.35, -0.3, 0.22)):
        p = at(x, y)
        c.circle(p, 0.09, fill="white", width=1.2)
        words(c, p[0] + dx, p[1] + dy, f"{x} and {y}", pos=pos)
    words(c, 11.4, 5.6, ["The truth lies near", "the grey triangle."], colour="mutedtext")
