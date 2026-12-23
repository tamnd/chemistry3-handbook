"""A1, Chapter 14, fig:qua-limits-first. First twenty results, then the lines, then the watch. The numbers are invented."""

from _a1_14 import ANALYTE, Chart, PRODUCT, TITRANT, page, words

from chb.figlib import FULL, figure

FIRST = (0.3, -1.0, 0.8, -0.2, 1.5, -0.7, 0.1, -1.7, 0.9, 0.4, -0.5, 1.1, -1.3, 0.6, -0.1, 1.9, -0.9, 0.2, -0.4, 0.0)
THEN = (0.5, -0.6, 1.2, -1.1, 0.3)


@figure("a1-14-limits-before-points", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three steps with arrows between them. One: twenty points without any lines. Two: a middle and two limits are laid through them, and a closed lock stands beside them. Three: the same lines go on to the "
            "right, and new points come one by one.")
def first(c):
    page(c, FULL, 2.0)
    for k, (x0, x1, head) in enumerate(((0.1, 3.7, "1. twenty results"), (4.55, 8.15, "2. the lines, once"), (9.0, 13.36, "3. the watch"))):
        words(c, ((x0 + x1) / 2, 4.75), r"\textbf{" + head + "}")
        if k == 0:
            c.polygon([(x0, 0.75), (x1, 0.75), (x1, 4.35), (x0, 4.35)], fill="#FBFCFD", color="light", width=0.6)
            for i, v in enumerate(FIRST):
                c.circle((x0 + 0.22 + 0.166 * i, 2.55 + v * 0.43), 0.065, n=16, fill=ANALYTE, color=None)
        elif k == 1:
            Chart(c, (x0, 0.75, x1, 4.35), 20).points(FIRST, r=0.065, join=False)
            c.rounded_rect(x1 - 0.55, 0.85, x1 - 0.1, 1.2, 0.04, fill=TITRANT, color=None)
            c.arc((x1 - 0.325, 1.2), 0.15, 0, 180, color=TITRANT, width=1.8)
        else:
            g = Chart(c, (x0, 0.75, x1, 4.35), 9)
            g.points(THEN, r=0.09, colour=PRODUCT)
            words(c, (g.x(6), g.y(0.45)), "...", pos="right", colour="mutedtext")
    for a in (3.8, 8.25):
        c.arrow((a, 2.55), (a + 0.65, 2.55), color="ink", width=1.4)
    for x, t in ((1.9, "a time of peace"), (6.35, "mean and scatter"), (11.18, "the lines stay")):
        words(c, (x, 0.35), t, colour="mutedtext")
