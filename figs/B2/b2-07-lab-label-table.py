"""B2, Chapter 7, fig:cit-lab-table. How many of ten games have the counter left after turn 3 and after turn 4."""

from math import comb

from _b2_07 import ACCENT, FULL, LABEL, SMALL, Frame, figure, page, say

H = 2.7


@figure("b2-07-lab-label-table", size=(FULL, H), kind="graph",
        alt="Two bar charts of the share of tries against the number of counters left of ten. After turn 3 the bars are highest at 5, with 25 percent, and fall to both sides. After turn 4 they are highest at 2, with 28 percent. A ring marks our ten games: 9 after turn 3 and 4 after turn 4.")
def draw(c):
    page(c, FULL, H)
    for x0, p, ours, t in ((1.0, 0.5, 9, "after turn 3"), (7.7, 0.25, 4, "after turn 4")):
        f = Frame(c, (-0.6, 10.6), (0, 32), (x0, 1.1, x0 + 5.4, 5.3))
        f.axes(range(11), (0, 10, 20, 30), "left of ten games", "percent of all tries")
        for k in range(11):
            v = 100 * comb(10, k) * p**k * (1 - p) ** (10 - k)
            (a, b), (u, w) = f(k - 0.36, 0), f(k + 0.36, v)
            if v > 0.05:
                c.polygon([(a, b), (u, b), (u, w), (a, w)], fill="#9FD3CE", color=ACCENT, width=0.7)
            if k == ours:
                q = f(k, v)
                c.circle((q[0], q[1] + 0.25), 0.14, color=LABEL, width=1.6)
        say(c, x0 + 5.6, 5.5, t, "left")
    say(c, 6.9, 6.55, "bars: computed for a fair coin; ring: ten games of our program", color="mutedtext", size=SMALL)
