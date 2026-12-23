"""Q1, Chapter 12, fig:huc-levels-of-chains. The levels of the chains with 2 to 10 atoms, one electron for each atom."""

from _q1_12 import FULL, GREY, SQUARE, TOTAL, alpha, chain, electron, fill, lines, math, np, page, solve

from chb.figlib import figure


@figure("q1-12-levels-of-chains", size=(FULL, 3.3), kind="energy-profile",
        alt="Nine columns of levels for the chains with 2 to 10 atoms. All lie between alpha plus 2 beta below and alpha minus 2 beta above, in pairs at equal "
            "distances from alpha. The lower half is dark, the upper half is pale. Chains with 3, 5, 7 and 9 atoms have one level at alpha with one electron. The "
            "step between the dark and the pale levels gets smaller from 2 to 0.569.")
def chains(c):
    page(c, FULL, 3.3)
    y0, s = 4.75, 1.62
    for v, name in ((2, r"\alpha + 2\beta"), (-2, r"\alpha - 2\beta"), (0, r"\alpha")):
        c.segment((1.85, y0 - s * v), (13.2, y0 - s * v), color="muted", width=0.7, dash="dashed")
        c.label((1.8, y0 - s * v), name, pos="left", gap=3)
    for n in range(2, 11):
        x, _ = solve(n, chain(n))
        assert np.allclose(x, [2 * math.cos(j * math.pi / (n + 1)) for j in range(1, n + 1)])
        occ, a = fill(x, n), 2.45 + 1.22 * (n - 2)
        for v, k in zip(x, occ, strict=True):
            colour = TOTAL if k == 2 else SQUARE if k == 1 else GREY
            c.segment((a - 0.4, y0 - s * v), (a + 0.4, y0 - s * v), color=colour, width=2.2 if k else 1.1)
            if k == 1:
                electron(c, a, y0 - s * v, h=0.42)
        c.label((a, 0.93), str(n), pos="center")
    assert round(2 * 2 * math.cos(5 * math.pi / 11), 3) == 0.569
    alpha(c, 1.85, 13.2, y0, name=False)
    lines(c, 7.3, 0.38, "number of atoms in the chain")
