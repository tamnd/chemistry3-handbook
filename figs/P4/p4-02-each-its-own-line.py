"""P4, Chapter 2, fig:fad-each-its-own-line. Each order in the view of the power 1 - n; the other three curves in grey."""

from _p4_02 import COLOUR, FULL, NAME, frame, left, page, view

from chb.figlib import figure

PANELS = ((0, "c", (0, 1), (0, 0.5, 1), ["0", "0.5", "1"]), (0.5, "\\sqrt{c}", (0, 1), (0, 0.5, 1), ["0", "0.5", "1"]),
          (1, "\\ln c", (-2, 0), (-2, -1, 0), ["\u22122", "\u22121", "0"]), (2, "1/c", (1, 3.5), (1, 2, 3), ["1", "2", "3"]))


@figure("p4-02-each-its-own-line", size=(FULL, 2.15), kind="graph",
        alt="Four small graphs against the time in ticks. In the first, c itself falls on a line for order zero. In the second, the root of c "
            "falls on a line for order one half. In the third, the logarithm falls on a line for order one. In the fourth, one over c rises "
            "on a line for order two. In each graph the other three curves are drawn in grey, and they bend.")
def own(c):
    page(c, FULL, 2.15)
    for i, (n, name, yr, yt, yl) in enumerate(PANELS):
        x0 = 0.72 + 3.38 * i
        f = frame(c, (0, 25), yr, (x0, 0.85, x0 + 2.35, 3.95))
        f.axes("t", name, xticks=(0, 10, 20), yticks=yt, yticklabels=yl, over=0.2)
        for m in (0, 0.5, 1, 2):
            pts = []
            for k in range(501):
                t = 0.05 * k
                v = left(m, t / 10)
                if v <= 1e-9:
                    if n < 1:
                        pts.append((t, 0.0))
                    break
                y = view(n, v)
                if not yr[0] <= y <= yr[1] + 1e-9:
                    break
                pts.append((t, y))
            c.path([f(*p) for p in pts], color=COLOUR[n] if m == n else "#B6BDC8", width=1.9 if m == n else 0.7)
        c.label((x0 + 1.2, 5.0), "\\text{order }" + NAME[n], pos="center", color=COLOUR[n])
