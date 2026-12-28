"""Q2, Chapter 12, fig:err-luck. Two heaps with opposite errors give a small mean error."""
from _q2_12 import COLORS, FULL, PLURAL, STRUT, figure, frame, lines, mark, me, np, num, of, page


@figure("q2-12-luck-has-two-errors", size=(FULL, 2.7), kind="graph",
        alt="Three rows on an axis from -6 to 8 kJ/mol. Alcohols: 15 points near 6, mean 6.0. Esters: 21 points from -5.5 to 0.2, mean -2.8. All together: both heaps, and between them, where no point lies, the mean 0.9.")
def chart(c):
    page(c, FULL, 2.7)
    f = frame(c, (-6.5, 8), (0, 3), (3.0, 1.35, 13.1, 6.3))
    t = (-6, -4, -2, 0, 2, 4, 6, 8)
    f.axes("", "", xticks=t, yticks=(), xticklabels=[num(v, 0) for v in t], grid=True, over=0)
    c.segment(f(0, 0), f(0, 3), color="ink", width=0.9)
    a, b = ([r["d"] for r in of(k)] for k in ("alcohol", "ester"))
    total = me(np.array(a + b))
    assert (len(a), len(b), f"{total:.1f}", f"{me(np.array(a)):.1f}", f"{me(np.array(b)):.1f}") == (15, 21, "0.9", "6.0", "-2.8")
    assert max(b) < 0.5 and min(a) > 4.5                 # no molecule of this list has an error near the mean
    for y, d, word in ((2.5, {"alcohol": a}, "15 alcohols"), (1.5, {"ester": b}, "21 esters"), (0.5, {"alcohol": a, "ester": b}, "both together")):
        every = [v for part in d.values() for v in part]
        for k, part in d.items():
            for i, v in enumerate(sorted(part)):
                mark(c, f(v, y + 0.13 * ((i % 3) - 1)), k)
        m = me(np.array(every))
        c.segment(f(m, y - 0.36), f(m, y + 0.36), color="ink", width=2.2)
        c.text((0.15, f(0, y)[1]), STRUT + word, pos="right", gap=0)
        c.text(f(m + (0.15 if y != 1.5 else 0), y + (0.3 if y == 0.5 else 0.43)), STRUT + "mean " + num(m, 1, True), pos="right" if y == 0.5 else "center", gap=0, size="footnotesize")
    lines(c, 8.05, 0.4, "error, kJ/mol")
