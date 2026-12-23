"""Q1, Chapter 3, fig:ope-two-functions-at-right-angles. The products of levels 1 and 2 and of levels 1 and 3, whose areas add up to zero."""

from _q1_03 import MINUS, PLUS, INK, W95, graph, hard, line, np, page, psi, text, wave

from chb.figlib import figure

H = 2.1
for k in (2, 3):
    u = (np.arange(4000) + 0.5) / 4000
    assert abs(np.mean([psi(1, x) * psi(k, x) for x in u])) < 1e-9


@figure("q1-03-two-functions-at-right-angles", size=(W95, H), kind="graph",
        alt="Two graphs over a box. The product of levels 1 and 2 is a hill in the left half and an equal valley in the right half. The product of levels 1 and 3 has a small hill at each side and one deep valley in the "
            "middle, which is as large as both hills together.")
def products(c):
    page(c, W95, H)
    for i, k in enumerate((2, 3)):
        x0 = 0.4 + 6.6 * i
        x1, base = x0 + 5.2, 2.75
        hard(c, x0, x1, 0.75, 4.55)
        line(c, x0, x1, base)
        wave(c, graph(lambda u: psi(1, u) * psi(k, u), x0, x1, base, 0.92), base, k=0.7)
        text(c, (x0 + x1) / 2, 4.95, rf"$\psi_1\psi_{k}$", INK, size="normalsize")
        spots = ((0.27, 0.6, "+", PLUS), (0.73, -0.6, "$-$", MINUS)) if k == 2 else ((0.17, 0.32, "+", PLUS), (0.5, -0.85, "$-$", MINUS), (0.83, 0.32, "+", PLUS))
        for x, y, s, col in spots:
            text(c, x0 + 5.2 * x, base + y, s, col, size="large")
        text(c, (x0 + x1) / 2, 0.3, "sum of the areas: 0", INK)
