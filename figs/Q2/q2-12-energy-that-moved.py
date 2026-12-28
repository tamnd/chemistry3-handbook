"""Q2, Chapter 12, fig:err-moved. The energy for taking the hydrogen molecule apart, from 1960 to today."""
from _q2_12 import BAD, FULL, HYBRID, INK, MEASURED, STRUT, by_others, figure, frame, lines, measured, page


@figure("q2-12-energy-that-moved", size=(FULL, 3.1), kind="graph",
        alt="Five stations from left to right on an axis from 36112 to 36119 per centimetre. 1960, measured: 36113.0 and 36113.6, with short bars. 1968, computed: 36117.4, with an arrow up. 1995, computed, 2009, measured, and today, measured: all at 36118.07.")
def chart(c):
    page(c, FULL, 3.1)
    f = frame(c, (0, 5), (112, 120), (1.8, 1.7, 13.2, 7.2))
    f.axes("", "", xticks=(), yticks=range(112, 120), yticklabels=[f"36\\,{v}" for v in range(112, 120)], grid=True, over=0)
    lines(c, 0.3, 7.6, "energy as wavenumber, cm$^{-1}$", pos="right", color="muted", size="footnotesize")
    for i, (year, what) in enumerate((("1960", "measured"), ("1968", "computed"), ("1995", "computed"), ("2009", "measured"), ("today", "measured"))):
        lines(c, f(i + 0.5, 0)[0], 1.25, year, what, step=0.48)
    for x, v, u, words in ((0.35, 113.0, 0.3, "113.0"), (0.65, 113.6, 0.6, "113.6")):
        c.segment(f(x, v - u), f(x, v + u), color=MEASURED, width=1.4)
        measured(c, f(x, v))
        c.text(f(x, v + u + 0.3), STRUT + words, gap=0, size="footnotesize")
    c.path([f(1, 117.4), f(5, 117.4)], color=HYBRID, width=1.0, dash="dashed")
    c.arrow(f(1.18, 117.4), f(1.18, 119.7), color=BAD, width=1.8)
    c.text(f(1.3, 119.5), STRUT + "the truth lies here", pos="right", gap=0, color=BAD, size="footnotesize")
    for x, v, words, mark in ((1.5, 117.4, "117.4", by_others), (2.5, 118.069, "118.069", by_others)):
        mark(c, f(x, v), HYBRID)
        c.text(f(x, v - 0.42 if v < 118 else v + 0.42), STRUT + words, gap=0, size="footnotesize")
    for x, words in ((3.5, "118.06962"), (4.5, "118.0696646")):
        measured(c, f(x, 118.07))
        c.text(f(x, 118.5), STRUT + words, gap=0, size="footnotesize")
