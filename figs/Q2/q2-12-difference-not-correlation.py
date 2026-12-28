"""Q2, Chapter 12, fig:err-not-correlation. Two methods with the same correlation and different errors."""
from _q2_12 import ALL, D, FORCE, FULL, HF, STRUT, figure, frame, lines, mae, np, num, page


@figure("q2-12-difference-not-correlation", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of computed against measured energies with the line of equal values. Left, the computed values of the file lie near the line; the mean absolute error is 3.0 kJ/mol. Right, an invented method gives twice as much each time, and its points lie on a steeper line; the mean absolute error is 11.6 kJ/mol. The correlation is 0.95 in both.")
def chart(c):
    page(c, FULL, 3.0)
    m = np.array([r["measured"] for r in ALL])
    k = np.array([r["computed"] for r in ALL])
    assert abs(np.corrcoef(m, k)[0, 1] - 0.948) < 0.001 and abs(mae(2 * k - m) - 11.6) < 0.05 and abs(mae(D) - 3.0) < 0.05
    for x0, v, col, head, foot in ((1.1, k, FORCE, "the values of the file", "MAE 3.0 kJ/mol"), (8.0, 2 * k, HF, "invented: twice as much", "MAE 11.6 kJ/mol")):
        f = frame(c, (-26, 16), (-40, 30), (x0, 1.3, x0 + 5.2, 6.1))
        f.axes("", "", xticks=(-20, 0), yticks=(-40, -20, 0, 20), xticklabels=[num(-20, 0), "0"], yticklabels=[num(t, 0) for t in (-40, -20, 0, 20)], grid=True, over=0)
        c.path([f(-26, -26), f(16, 16)], color="ink", width=1.0)
        for p, q in zip(m, v, strict=True):
            if q > -40:
                c.point(f(p, q), color=col, r=1.5)
        lines(c, x0 + 2.6, 7.15, head, "correlation 0.95, " + foot, size="footnotesize", step=0.45)
        lines(c, x0 + 2.6, 0.4, "measured, kJ/mol", size="footnotesize")
    assert (2 * k).min() > -40
