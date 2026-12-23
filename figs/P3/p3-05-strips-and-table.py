"""P3, Chapter 5, fig:low-strips. Ten strips of 30 K against the table of 1951."""

from _p3_05 import ENTROPY, YRATIO, C, S, curve, draw, page, physics, ratio, rect, tint, top, words

from chb.figlib import FULL, figure


@figure("p3-05-strips-and-table", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="The curve of heat capacity over temperature with ten strips of 30 K. Their areas are 11.76, 23.84, 21.41, 18.81, 17.15, 16.13, 15.51, 15.14, 14.94 and 14.81. The sum ends at 169.50, and the "
            "table has 168.49.")
def strips(c):
    page(c, FULL, 3.5)
    f = physics.Frame(c, (0, 300), (0, 0.9), box=(1.6, 2.6, 13.1, 8.0))
    tops = [C(15.0 + 30 * k) / (15.0 + 30 * k) for k in range(10)]
    total = 0.0
    for name, y in (("strip", 1.55), ("sum", 1.0), ("table", 0.45)):
        words(c, 0.1, y, name, {"strip": "mutedtext", "sum": "ink", "table": ENTROPY}[name], pos="right", size="footnotesize")
    for k, h in enumerate(tops):
        a, b = f(30 * k, 0), f(30 * k + 30, h)
        rect(c, a[0], a[1], b[0], b[1], tint(ENTROPY, 0.78 if k % 2 else 0.68), ENTROPY, 0.7)
        total += 30 * h
        x = f(30 * k + 15, 0)[0]
        words(c, x, 1.55, f"{30 * h:.2f}", "mutedtext", size="footnotesize")
        words(c, x, 1.0, f"{total:.2f}", size="footnotesize")
        words(c, x, 0.45, f"{S(30 * k + 30):.2f}", ENTROPY, size="footnotesize")
    assert (round(total, 1), round(S(300), 1)) == (169.5, 168.5), (total, S(300))
    f.axes("", "", "", "", xticks=range(0, 301, 30), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    draw(c, f, curve(ratio, 0, 300), ENTROPY, 2.0)
    top(c, 8.6, YRATIO)
    words(c, *f(262, 0.8), "temperature in K", "mutedtext")
