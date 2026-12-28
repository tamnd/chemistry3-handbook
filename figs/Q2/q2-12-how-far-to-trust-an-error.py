"""Q2, Chapter 12, fig:err-how-far. The mean absolute error of each kind with its own range."""
from _q2_12 import COLORS, FULL, KINDS, PLURAL, STRUT, figure, frame, lines, mae, mark, np, num, of, page


@figure("q2-12-how-far-to-trust-an-error", size=(FULL, 2.9), kind="graph",
        alt="Six rows with a point and a bar on an axis from 0 to 7 kJ/mol: alkanes 1.5 from 1.0 to 1.9, alkenes 4.2 from 4.0 to 4.4, benzene with a chain 0.5 from 0.3 to 0.6, alcohols 6.0 from 5.8 to 6.3, ketones 0.9 from 0.6 to 1.1, esters 2.9 from 2.2 to 3.5. A dashed line stands at 2.5.")
def chart(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 7), (0, 6), (4.0, 1.35, 13.1, 6.7))
    f.axes("", "", xticks=range(8), yticks=(), grid=True, over=0)
    c.path([f(2.5, 0), f(2.5, 6.1)], color="ink", width=1.2, dash="dashed")
    lines(c, f(2.5, 0)[0], 7.1, "uncertainty of most measured values, 2.5", size="footnotesize")
    want = ("1.0 1.9", "4.0 4.4", "0.3 0.6", "5.8 6.3", "0.6 1.1", "2.2 3.5")
    for i, k in enumerate(KINDS):
        d = np.array([r["d"] for r in of(k)])
        state, m = 2014, []
        for _ in range(1000):                          # the die and the seed of the program 12-doubt
            total = 0.0
            for _ in d:
                state = state * 16807 % 2147483647
                total += abs(d[state % len(d)])
            m.append(total / len(d))
        m.sort()
        assert f"{m[24]:.1f} {m[974]:.1f}" == want[i], (k, m[24], m[974])
        y = 5.5 - i
        c.segment(f(m[24], y), f(m[974], y), color=COLORS[k], width=2.4)
        mark(c, f(mae(d), y), k, r=0.11)
        c.text((0.15, f(0, y)[1]), STRUT + PLURAL[k], pos="right", gap=0)
        c.text(f(m[974] + 0.12, y), STRUT + num(mae(d), 1), pos="right", gap=0, size="footnotesize")
    lines(c, 8.55, 0.4, "mean absolute error, kJ/mol")
