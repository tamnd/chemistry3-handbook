"""T2, Chapter 9, fig:dst-steps-frame-by-frame. Six pictures of one drawing, from the frame to the end."""

from _t2_09 import FULL, OUR, curve, dot, frame, graph, page, rect, stairs, words

from chb.figlib import figure

SHOTS = ((0, True, "the frame"), (1, True, "the first step"), (3, True, "three steps"), (6, False, "step 6 passes the feed"),
         (6, True, "down to the lower line"), (12, True, "the end"))


@figure("t2-09-steps-frame-by-frame", size=(FULL, 3.6), kind="graph",
        alt="Six small squares. The first has only the curve and the lines. The next ones have one step and three steps. In the fourth the "
            "sixth step goes past the feed. In the fifth it goes down to the lower line. The last one has twelve corners and ends "
            "below 0.05.")
def views(c):
    page(c, FULL, 3.6)
    side = 3.45
    for k, (n, last, name) in enumerate(SHOTS):
        x, y = 0.75 + (k % 3) * 4.4, 4.95 - (k // 3) * 4.6
        g = graph(c, (x, y, x + side, y + side), (0, 1), (0, 1), [], [], over=0)
        rect(c, x, y, x + side, y + side, colour="light", width=0.6)
        c.path([g(0, 0), g(1, 1)], color="muted", width=0.7)
        curve(c, g, width=1.4)
        frame(c, g, OUR, width=1.3)
        if n:
            stairs(c, g, OUR, n, last, width=1.1)
            for p in OUR.floors[:n]:
                dot(c, g(*p), r=0.05)
        words(c, x - 0.35, y + side - 0.05, str(k + 1), colour="mutedtext")
        words(c, x + side / 2, y - 0.32, name)
