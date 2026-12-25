"""B2, Chapter 7, fig:cit-check-label. Three curves for the share of a label in the circle."""

from _b2_07 import FULL, Frame, after, figure, page, say

H = 2.6


@figure("b2-07-check-label", size=(FULL, H), kind="graph",
        alt="Three curves of the share in percent against the number of turns from 0 to 10. A is at 100 at turn 0 and at 0 from turn 1. B is at 100 up to turn 1 and at 0 from turn 2. C is at 100 up to turn 2 and then falls to one half in each turn, to less than 1 at turn 9.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 10), (0, 100), (1.9, 1.15, 12.4, 5.5))
    f.axes(range(11), (0, 25, 50, 75, 100), "turns", "percent still in the circle")
    rows = {"A": [100] + [0] * 10, "B": [100] + [100 * sum(after(n, "C")) for n in range(1, 11)], "C": [100] + [100 * sum(after(n)) for n in range(1, 11)]}
    assert rows["C"][9] < 1 < rows["C"][8]
    for (t, row), dash, at in zip(rows.items(), ("dotted", "dashed", "solid"), ((0.35, 45), (1.35, 45), (3.3, 48)), strict=True):
        c.path([f(n, v) for n, v in enumerate(row)], width=1.6, dash=dash)
        for n, v in enumerate(row):
            c.circle(f(n, v), 0.07, fill="black" if t == "C" else "white", width=0.9)
        say(c, *f(*at), t, "right")
