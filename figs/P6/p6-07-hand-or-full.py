"""P6, Chapter 7, fig:keq-hand-full. What each step of care does to the constant of hydrogen iodide."""

from _p6_07 import BULBS, FACTOR, FULL, GREY, MEASURED, SMALL, graph, k_hi, page, rect, words

from chb.figlib import figure

T = 700.15


@figure("p6-07-hand-or-full", size=(FULL, 2.5), kind="graph",
        alt="Three bars on an axis that starts at 50: 56.9 with the short formulas, 54.7 with the full sum for H2, 54.4 with the full sums for all "
            "three. A broken line at 52.9 is the measured value.")
def f(c):
    page(c, FULL, 2.5)
    g = graph(c, (1.6, 1.25, 12.9, 5.5), (0, 3), (50, 58), [], [50, 52, 54, 56, 58], "", "$K$ at 427 °C")
    for i, name in enumerate(("short formulas", "full sum for H$_2$", "full sums for all three")):
        v = k_hi(T, i)
        a, b = g(i + 0.22, 50), g(i + 0.78, v)
        rect(c, *a, *b, color=FACTOR, fill=FACTOR, k=(0.85, 0.65, 0.45)[i], width=0.9)
        words(c, (a[0] + b[0]) / 2, b[1] + 0.25, f"{v:.1f}")
        words(c, (a[0] + b[0]) / 2, 0.85, name, size=SMALL)
    m = dict(BULBS)[427]
    c.segment(g(0, m), g(3, m), color=MEASURED, width=1.3, dash="dashed")
    words(c, *g(1, m + 0.45), "measured", size=SMALL)
    words(c, 7.2, 0.25, "The axis begins at 50, so that you see the steps.", size=SMALL, color=GREY)
