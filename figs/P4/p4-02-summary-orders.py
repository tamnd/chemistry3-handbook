"""P4, Chapter 2, fig:fad-summary-orders. Five orders side by side: the curve, the straight view, three half-lives, the end."""

from _p4_02 import COLOUR, FULL, NAME, frame, left, page, tint, view, when

from chb.figlib import figure

COLS = ((0, "c"), (0.5, "\\sqrt{c}"), (1, "\\ln c"), (1.5, "1/\\sqrt{c}"), (2, "1/c"))
END = {0: "ends at 2", 0.5: "ends at 3.4", 1: "no end", 1.5: "no end", 2: "no end"}
assert round(when(0.5, 0), 1) == 3.4


@figure("p4-02-summary-orders", size=(FULL, 3.3), kind="three-views",
        alt="Five columns for the orders 0, one half, 1, three halves and 2. Each has the falling curve, a straight line in its own view, a bar of three "
            "half-lives and a word on its end. The views are c, the root of c, the logarithm, one over the root and one over c. The half-lives get shorter "
            "below order one, stay equal at one and get longer above it. The orders 0 and one half end at 2 and at 3.4 half-lives.")
def table(c):
    page(c, FULL, 3.3)
    for i, (n, name) in enumerate(COLS):
        x0, w, col = 0.4 + 2.64 * i, 1.85, COLOUR[n]
        c.label((x0 + w / 2, 7.95), "\\text{order }" + NAME[n], pos="center", color=col)
        f = frame(c, (0, 5), (0, 1), (x0, 5.4, x0 + w, 7.1))
        f.axes("", "c", xticks=(), yticks=(), over=0.12)
        f.curve(lambda t, n=n: left(n, t), 0, min(5, when(n, 0) if n < 1 else 5), color=col, width=1.5)
        far = when(n, 0.125) if n else 2.0
        ys = view(n, 1.0), view(n, 0.125) if n else 0.0
        g = frame(c, (0, far), (min(ys), max(ys)), (x0, 2.95, x0 + w, 4.55))
        g.axes("", name, xticks=(), yticks=(), over=0.12)
        c.segment(g(0, ys[0]), g(far, ys[1]), color=col, width=1.5)
        ts = [when(n, 0.5 ** k) for k in range(4)]
        for k in range(3):
            a, b = x0 + 2.4 * ts[k] / 7, x0 + 2.4 * ts[k + 1] / 7
            c.path([(a, 1.65), (b, 1.65), (b, 2.05), (a, 2.05)], closed=True, color=col, width=0.6, fill=tint(col, 0.35 + 0.25 * k))
        c.text((x0 + w / 2, 0.85), END[n], pos="center", color="muted")
