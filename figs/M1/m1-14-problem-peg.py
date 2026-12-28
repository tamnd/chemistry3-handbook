"""M1, Chapter 14: both averages of a peg when it is new, after one summer and after two."""

from _m1_14 import ONE, SUMMERS, TWO, bar, graph, page, peg, says, words

from chb.figlib import FULL, figure

H = 2.4


@figure("m1-14-problem-peg", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three pairs of bars, in thousands of grams per mole. New: number average 60.1 and mass average 120.5. After one summer: 53.2 "
             "and 106.3. After two summers: 19.4 and 38.9.")
def peg_bars(c):
    page(c, FULL, H)
    f = graph(c, (0, 3), (0, 135), (1.3, 1.25, 10.6, 4.95), (), (0, 50, 100), "", "molar mass in 1000 g/mol")
    for k, (q, t) in enumerate(SUMMERS):
        mid = k + 0.5
        for j, (v, ink) in enumerate(zip(peg(q), (ONE, TWO), strict=True)):
            a, b = f(mid - 0.3 + 0.31 * j, 0)[0], f(mid - 0.01 + 0.31 * j, 0)[0]
            h = f(0, v / 1000)[1]
            bar(c, a, 1.25, b, h, ink, 0.5)
            words(c, (a + b) / 2, h + 0.25, f"{v / 1000:.1f}", ink)
        words(c, f(mid, 0)[0], 0.8, t)
    for y, t, ink in ((4.3, "$M_\\mathrm{n}$", ONE), (3.55, "$M_\\mathrm{w}$", TWO)):
        bar(c, 11.2, y - 0.17, 11.6, y + 0.17, ink, 0.5)
        words(c, 11.8, y, t, ink, "right")
    says(c, 13.2, 0.3, "simulated")
