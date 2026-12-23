"""P3, Chapter 12, fig:ext-without-mixing. The same uphill reaction without mixing and with it."""

from _p3_12 import GIBBS, LEFT, RIGHT, bottom, dot, page, ph, tint, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"
X = bottom(5)
assert round(X, 3) == 0.117 and round(valley(X, 5), 2) == -0.31


@figure("p3-12-without-mixing-no-valley", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the same reaction with a standard Gibbs energy of plus 5 kJ/mol. On the left, with A and B in two boxes, a "
            "straight line climbs from 0 to 5 kJ and the lowest point is the start. On the right, in one box, the curve first falls to "
            "minus 0.31 kJ at 12 percent of B and then climbs to 5.")
def without(c):
    page(c, FULL, 2.9)
    for k, (fn, x) in enumerate(((lambda x: 5 * x, 0), (lambda x: valley(x, 5), X))):
        x0 = 1.15 + 6.75 * k
        f = ph.Frame(c, (0, 1), (-1.6, 5.2), box=(x0, 0.9, x0 + 4.6, 5.3))
        f.axes("x", "G_\\mathrm{sys}", "", "kJ", xticks=(0, 0.5, 1), yticks=(-1, 0, 1, 2, 3, 4, 5), yticklabels=("−1", "0", "", "", "", "", "5"),
               grid=False)
        c.segment(f(0, 0), f(1, 0), color="muted", width=0.6)
        f.curve(fn, 0, 1, color=GIBBS, width=2.0, n=400)
        dot(c, f(x, fn(x)), r=0.11)
        words(c, f(x, 0) + (0.25, -0.42 if not k else -0.68), "stays at the start" if not k else "stops at 12 \\%", pos="right", gap=0)
        y = 6.05
        for j in range(2):
            u = x0 + 1.9 + j * 0.9
            both = LEFT if j == 0 else RIGHT
            c.path([(u, y), (u + 0.9, y), (u + 0.9, y + 0.62), (u, y + 0.62)], closed=True, color=None, fill=tint(both, 0.55 if not k else 0.75))
            if not k:
                c.text((u + 0.45, y + 0.31), "$\\mathrm{" + "AB"[j] + "}$", color=both)
        c.path([(x0 + 1.9, y), (x0 + 3.7, y), (x0 + 3.7, y + 0.62), (x0 + 1.9, y + 0.62)], closed=True, width=1.0)
        if k:
            words(c, (x0 + 2.8, y + 0.31), "A and B")
        else:
            c.segment((x0 + 2.8, y), (x0 + 2.8, y + 0.62), width=1.0)
        words(c, (x0 + 3.8, y + 0.31), "one box" if k else "two boxes", pos="right", gap=2)
