"""Q1, Chapter 8, fig:hli-two-pulls-one-push. The three costs of helium and their sum, without the push and as it is."""

from _q1_08 import INK, KINETIC, NEAR, POTENTIAL, PUSH, TOTAL, bar, frame, page, text, upright

from chb.figlib import figure

H = 3.0
COSTS = ((4.0, -8.0, 0.0), (2.9037, -6.7533, 0.94582))


@figure("q1-08-two-pulls-one-push", size=(NEAR, H), kind="graph",
        alt="Two groups of four bars in hartree. Without the push: motion plus 4, pull minus 8, no push, sum minus 4. Real helium: motion plus 2.904, pull minus 6.753, push plus 0.946, sum minus 2.904. The bar of the push is the shortest.")
def costs(c):
    page(c, NEAR, H)
    f = frame(c, (0, 11), (-8.8, 5.4), (1.25, 0.75, 12.4, 6.95))
    upright(c, f, (-8, -6, -4, -2, 0, 2, 4), unit=r"E_\mathrm{h}")
    c.segment(f(0, 0), f(11, 0), color=INK, width=0.7)
    for k, (group, name) in enumerate(zip(COSTS, ("without the push", "helium as it is"))):
        total = sum(group)
        for i, (v, col, word) in enumerate(zip((*group, total), (KINETIC, POTENTIAL, PUSH, TOTAL), ("motion", "pull", "push", "sum"))):
            x = 1.15 + 5.35 * k + 1.25 * i
            if v:
                bar(c, f(x, 0)[0], f(0, 0)[1], f(0, v)[1], 0.8, col)
            text(c, *f(x, max(v, 0)), word, col, "above", gap=3)
            text(c, *f(x, min(v, 0)), f"${v:.3f}$" if k and v else f"${v:.0f}$", INK, "below", gap=3)
        text(c, *f(3.02 + 5.35 * k, -8.8), name, INK, "below", gap=6)
    assert round(sum(COSTS[1]), 3) == -2.904
