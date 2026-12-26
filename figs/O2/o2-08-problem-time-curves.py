"""O2, Chapter 8, fig:mic-problem-curves. Near and far product with two partners; invented constants, computed shares."""

from _o2_08 import FAR, FULL, NEAR, curves, figure, page, say

H = 2.35


@figure("o2-08-problem-time-curves", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs of the share in per cent against time from 0.1 to 100, with equal steps for equal factors. Partner X: the orange line of the near product climbs to about 70 per cent and falls to nearly zero, and the blue dashed line of the far product climbs to 98 per cent. Partner Y: the orange line climbs to 91 per cent and stays, and the blue dashed line stays at 9 per cent.")
def two(c):
    page(c, FULL, H)
    for x0, k, title, words in ((1.1, (2.0, 0.5, 0.2, 1e-4), "partner X", (("near", NEAR, -0.25, 0.72), ("far", FAR, 1.05, 0.62))),
                                (7.95, (2.0, 0.0, 0.2, 0.0), "partner Y", (("near", NEAR, 1.2, 0.81), ("far", FAR, 1.2, 0.2)))):
        curves(c, (x0, 1.05, x0 + 5.3, 5.15), k, lo=-1, hi=2, words=words, ticks=(0.1, 1, 10, 100), title=title)
        say(c, x0 + 2.65, 0.28, "time", "mutedtext")
    say(c, 0.15, 5.65, "share in \\%", "mutedtext", "right")
