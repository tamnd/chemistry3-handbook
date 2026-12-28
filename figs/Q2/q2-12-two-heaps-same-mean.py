"""Q2, Chapter 12, fig:err-two-heaps. Two heaps of errors with the same mean absolute error."""
from _q2_12 import BAD, FORCE, FULL, GOOD, HF, INK, STRUT, figure, frame, lines, mae, me, np, num, page


@figure("q2-12-two-heaps-same-mean", size=(FULL, 2.7), kind="graph",
        alt="Two heaps of 40 points each on an axis of errors from minus 10 to 10 kJ/mol. The first heap stands between 3 and 5. The second reaches from minus 10 to 10. The mean absolute error is 4 in both. The mean error is 4 in the first and 0 in the second.")
def chart(c):
    page(c, FULL, 2.7)
    first = {3: 10, 4: 20, 5: 10}
    side = {1: 3, 2: 2, 3: 3, 4: 2, 5: 2, 6: 2, 7: 1, 8: 1, 9: 1, 10: 1}
    second = {0: 4, **side, **{-k: n for k, n in side.items()}}
    for heap, mean in ((first, 4), (second, 0)):
        d = np.repeat(list(heap), list(heap.values()))
        assert len(d) == 40 and abs(mae(d) - 4) < 1e-9 and abs(me(d) - mean) < 1e-9
    for x0, heap, col, head, m in ((0.3, first, GOOD, "always too high", 4), (7.0, second, HF, "wrong in both directions", 0)):
        f = frame(c, (-11, 11), (0, 21), (x0, 1.3, x0 + 6.1, 5.5))
        f.axes("", "", xticks=(-10, -5, 0, 5, 10), xticklabels=[num(v, 0) for v in (-10, -5, 0, 5, 10)], yticks=(), over=0)
        for v, n in heap.items():
            for k in range(n):
                c.point(f(v, 0.6 + k), color=col, r=2.0)
        c.path([f(0, 0), f(0, 21)], color="muted", width=0.8, dash="dashed")
        lines(c, x0 + 3.05, 6.55, head, f"ME {num(m, 0)}, MAE 4 kJ/mol", step=0.5, color=col)
        lines(c, x0 + 3.05, 0.4, "error, kJ/mol")
