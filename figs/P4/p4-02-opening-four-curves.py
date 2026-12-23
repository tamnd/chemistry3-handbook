"""P4, Chapter 2, fig:fad-opening-four-curves. The four curves up to ten ticks; a sheet of paper lies on the rest."""

from _p4_02 import FULL, frame, left, page

from chb.figlib import MARK, figure


@figure("p4-02-opening-four-curves", size=(FULL, 2.2), kind="graph",
        alt="What is left against the time in ticks of a clock. Four curves begin at 100 and meet again at 50 after ten ticks. Between "
            "these two points they lie close beside each other. A sheet of paper hides everything after ten ticks.")
def opening(c):
    page(c, FULL, 2.2)
    f = frame(c, (0, 40), (0, 100), (1.05, 0.85, 12.9, 5.0))
    f.axes("\\text{ticks}", "\\text{left}", xticks=range(0, 41, 10), yticks=(0, 25, 50, 75, 100), over=0.25)
    for n in (0, 0.5, 1, 2):
        f.curve(lambda t, n=n: 100 * left(n, t / 10), 0, 10, color="ink", width=0.8)
    (x0, y0), (x1, y1) = f(10.35, -2), f(39.6, 106)
    c.path([(x0, y0 + 0.12), (x1 - 0.1, y0), (x1, y1 - 0.7), (x1 - 0.75, y1), (x0 + 0.05, y1 - 0.05)], closed=True, width=0.8,
           fill="#F3F1EA", layer=MARK)
    c.path([(x1, y1 - 0.7), (x1 - 0.7, y1 - 0.62), (x1 - 0.75, y1)], width=0.7, fill="#E2DED2", layer=MARK)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 + 0.2), "a sheet of paper", pos="center", color="muted")
    c.point(f(0, 100), color="ink", r=2.2)
    c.point(f(10, 50), color="ink", r=2.2)
