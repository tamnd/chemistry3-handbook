"""T4, Chapter 4, Section 5. What the plant gains and what the loop carries against the purge. The still picture of a moving figure."""

from _t4_04 import FULL, RIGHT, ROUND, curve, figure, mark, page, plant, plot, words

H = 2.9


@figure("t4-04-purge-and-gain", size=(FULL, H), kind="graph",
        alt="Two graphs side by side against the purge from 0 to 10 percent of the unreacted gas. Left, the share of the fresh gas that becomes ammonia falls from 100 to 64 percent. Right, the flow into the converter falls from 6.7 to 4.3 times the fresh gas. Squares mark 1, 2 and 5 percent: 95, 90 and 78 percent, and 6.3, 6.0 and 5.2 times.")
def way(c):
    page(c, FULL, H)
    left = plot(c, (1.2, 1.2, 6.0, 5.9), (0, 10), (50, 100), (0, 2, 4, 6, 8, 10), (50, 60, 70, 80, 90, 100), "purge, percent", "becomes ammonia, percent", grid=True)
    right = plot(c, (8.0, 1.2, 12.8, 5.9), (0, 10), (0, 8), (0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8), "purge, percent", "flow, times the fresh gas", grid=True)
    curve(c, left, lambda p: 100 * plant(p / 100)[0], 0, 10, RIGHT, width=2.0)
    curve(c, right, lambda p: plant(p / 100)[1], 0, 10, ROUND, width=2.0)
    for p in (1, 2, 5):
        share, flow = plant(p / 100)
        x, y = left(p, 100 * share)
        mark(c, x, y, RIGHT)
        words(c, x + 0.12, y + 0.22, f"{100 * share:.0f}", pos="right", colour=RIGHT)
        x, y = right(p, flow)
        mark(c, x, y, ROUND)
        words(c, x + 0.02, y + 0.32, f"{flow:.1f}", colour=ROUND)
    words(c, 13.3, 7.05, "computed with 15 percent in one pass", pos="left", colour="mutedtext")
