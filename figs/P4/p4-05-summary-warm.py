"""P4, Chapter 5, fig:war-summary. The line of Arrhenius on one page: its slope, its factor, its band, its middle and its bends."""

from _p4_05 import COLD, FULL, INK, LINE, N2O5, READY, USED, WARM, area, card, dots, frame, math, np, page, text

from chb.figlib import figure

H = 3.5
X = np.linspace(0, 3.55, 60)


def small(c, x, y, name, words, g):
    """A small graph of a bend."""
    card(c, x, y, x + 3.55, y + 2.0, fill="white")
    v = [g(j / 40) for j in range(41)]
    f = frame(c, (0, 1), (min(v), max(v)), (x + 0.2, y + 0.3, x + 1.3, y + 1.7))
    f.curve(g, 0, 1, color=LINE, width=1.7)
    text(c, x + 1.5, y + 1.3, name, INK, "right", gap=0, size="footnotesize")
    text(c, x + 1.5, y + 0.75, words, "muted", "right", gap=0, size="footnotesize")


@figure("p4-05-summary-warm", size=(FULL, H), kind="graph",
        alt="Left, the line of Arrhenius from the five points at the right end of the axis to the left edge, with its band. Marks: the slope is the mean of those that react minus the mean of all; "
            "the middle is known to 2 percent; the factor at the edge to a half. Right, three small bent lines: side by side, in a row, dying catalyst.")
def summary(c):
    page(c, FULL, H)
    f = frame(c, (0, 3.8), (-15, 37), (0.8, 0.95, 8.4, 8.0))
    f.axes("1000/T", r"\ln k", "", "", xticks=(0, 1, 2, 3), yticks=(), over=0.2)
    m, u = np.array([N2O5.ln(v / 1e3) for v in X]), 2.5 * N2O5.u(X / 1e3)
    area(c, f, [*zip(X, m + u, strict=True), *zip(X[::-1], (m - u)[::-1], strict=True)], LINE, 0.75)
    c.segment(f(0, m[0]), f(X[-1], m[-1]), color=LINE, width=1.4)
    dots(c, f, N2O5.x * 1e3, N2O5.y, INK, 2.0)
    c.circle(f(0, m[0]), 0.12, n=30, color=READY, fill="white", width=1.2)
    text(c, *f(0, m[0]), r"factor $A$: far away, to a half", READY, "above right", gap=9, size="footnotesize")
    a, b = 1.45, 2.15
    ya, yb = (N2O5.ln(v / 1e3) for v in (a, b))
    c.path([f(a, ya), f(b, ya), f(b, yb)], color=USED, width=1.0)
    for j, w in enumerate(("the slope is", "the mean of those that react", "minus the mean of all")):
        text(c, f(b, ya)[0], f(b, ya)[1] + 0.35 - 0.45 * j, w, USED, "right", gap=7, size="footnotesize")
    p = f(N2O5.xm * 1e3, N2O5.ym)
    c.circle(p, 0.2, n=36, color=READY, width=1.0)
    text(c, p[0] - 0.15, p[1] - 0.45, r"middle: to 2\,\%", READY, "left", gap=6, size="footnotesize")
    text(c, 0.95, 1.22, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 8.75, 2.4, "cold", COLD, "left", gap=0, size="footnotesize")
    text(c, 11.6, 8.2, "and when it bends:", "ink")
    small(c, 9.8, 5.75, "bends up", "side by side", lambda v: math.log(math.exp(-1.2 * v) + math.exp(-9 * v + 3)))
    small(c, 9.8, 3.45, "bends down", "in a row", lambda v: -math.log(math.exp(1.0 * v) + math.exp(9 * v - 4.5)))
    small(c, 9.8, 1.15, "turns round", "catalyst dies", lambda v: -2.2 * v - math.log(1 + math.exp(-16 * (v - 0.3))))
