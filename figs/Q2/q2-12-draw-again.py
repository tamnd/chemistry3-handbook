"""Q2, Chapter 12, fig:err-draw-again. The mean absolute errors of 1000 lists drawn from the 74 errors."""
from _q2_12 import D, FULL, HYBRID, INK, STRUT, figure, frame, lines, mae, np, page, tint


def lists(n=1000, seed=2014):
    """The mean absolute errors of n new lists, drawn with the die of examples/F5/fit, as in the program 12-doubt."""
    state, out = seed, []
    for _ in range(n):
        total = 0.0
        for _ in D:
            state = state * 16807 % 2147483647
            total += abs(D[state % len(D)])
        out.append(total / len(D))
    return out


@figure("q2-12-draw-again", size=(FULL, 2.7), kind="graph",
        alt="A heap of 1000 mean absolute errors between 2.2 and 3.8 kJ/mol with its top near 3.0. A bar under it marks the middle 950, from 2.5 to 3.5.")
def chart(c):
    page(c, FULL, 2.7)
    m = np.sort(lists())
    lo, hi = m[24], m[974]
    assert f"{lo:.1f} {hi:.1f}" == "2.5 3.5" and m[0] > 2.0 and m[-1] < 4.0
    f = frame(c, (2, 4), (0, 1), (0.6, 1.5, 12.9, 6.3))
    h, e = np.histogram(m, bins=np.arange(2, 4.001, 0.05))
    p = [f(2, 0)]
    for v, x in zip(h, e, strict=False):
        p += [f(x, 0.95 * v / h.max()), f(x + 0.05, 0.95 * v / h.max())]
    c.polygon([*p, f(4, 0)], color=HYBRID, fill=tint(HYBRID, 0.7), width=0.8)
    f.axes("", "", xticks=(2, 2.5, 3, 3.5, 4), xticklabels=["2.0", "2.5", "3.0", "3.5", "4.0"], yticks=(), over=0)
    c.segment(f(lo, 0.06), f(hi, 0.06), color=INK, width=3.0)
    c.path([f(mae(D), 0), f(mae(D), 1.02)], color="ink", width=1.0, dash="dashed")
    c.text(f(mae(D) + 0.02, 1.05), STRUT + "all 74", pos="right", gap=0)
    c.text(f(hi + 0.12, 0.35), STRUT + "950 of 1000", pos="right", gap=0)
    lines(c, 6.75, 0.5, "mean absolute error of a new list of 74, kJ/mol")
