"""T2, Chapter 1, fig:stw-crowd-after-steps. The shares of all ways after 4, 16 and 64 steps, for each place that a walker can reach."""

from _t2 import MOLECULES, SUGAR, says, words
from _t2_01 import crowd, graph, math, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-crowd-after-steps", size=(FULL, 2.8), kind="graph",
        alt="Three graphs with bars on the same axis from minus 24 to 24 steps. After 4 steps the heap is narrow and high, after 16 "
            "steps twice as wide and half as high, after 64 steps again twice as wide and half as high.")
def views(c):
    page(c, FULL, 2.8)
    for i, n in enumerate((4, 16, 64)):
        x = 1.35 + 4.15 * i
        g = graph(c, (x, 1.45, x + 3.55, 5.4), (-24, 24), (0, 0.4), [-20, 0, 20], [0, 0.2, 0.4] if i == 0 else [], "place in steps",
                "share at a place" if i == 0 else "", low=0.8)
        for p, share in crowd(n).items():
            if abs(p) <= 24:
                a, b = g(p - 0.75, 0), g(p + 0.75, share)
                rect(c, a[0], a[1], b[0], b[1], colour=MOLECULES, fill=MOLECULES, k=0.45, width=0.4)
        r = math.sqrt(n)
        top = crowd(n)[0] + 0.045
        c.arrow(g(-r, top), g(r, top), color=SUGAR, width=1.1, both=True)
        words(c, g(r, top)[0] + 0.12, g(r, top)[1], f"±{r:.0f}", pos="right", colour=SUGAR)
        words(c, x + 1.8, 6.65 if i else 6.65, f"after {n} steps")
    says(c, 13.3, 0.22, "counted")
