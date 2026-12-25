"""B2, Chapter 7, fig:cit-share. The share of each label that is still in the circle."""

from _b2_07 import FULL, LABEL, Frame, after, figure, page, say

H = 2.7
OTHER = "#1D4ED8"


@figure("b2-07-share-left", size=(FULL, H), kind="graph",
        alt="Share in percent against the number of turns from 0 to 8. The carboxyl carbon is at 100 up to turn 1 and at 0 from turn 2. The methyl carbon is at 100 up to turn 2, then 50, 25, 12.5, 6, 3 and 2.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 8), (0, 100), (1.9, 1.15, 12.4, 5.75))
    f.axes(range(9), (0, 25, 50, 75, 100), "turns", "percent still in the circle")
    m = [100] + [100 * sum(after(n)) for n in range(1, 9)]
    k = [100] + [100 * sum(after(n, "C")) for n in range(1, 9)]
    for row, ink, dash in ((k, OTHER, "dashed"), (m, LABEL, "solid")):
        c.path([f(n, v) for n, v in enumerate(row)], color=ink, width=1.5, dash=dash)
        for n, v in enumerate(row):
            c.circle(f(n, v), 0.09, fill=ink if row is m else "white", color=ink, width=1.2)
    say(c, *f(3.15, 60), "methyl carbon: half goes in each turn", "right", LABEL)
    say(c, *f(0.1, 32), "carboxyl carbon:", "right", OTHER)
    say(c, *f(0.1, 22), "all of it in turn 2", "right", OTHER)
    say(c, 12.6, 5.75, "computed", "left", "mutedtext")
