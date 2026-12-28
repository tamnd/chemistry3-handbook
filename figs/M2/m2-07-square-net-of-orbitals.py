"""M2, Chapter 7, fig:rtb-net. The signs on a square net at three corners of the map of k, and the energies."""

from _m2_bands import BACK, FULL, beads, figure, page, say

CORNERS = [("\\Gamma", 0, 0, "all the same sign", r"\alpha + 4\beta"), ("X", 1, 0, "stripes", r"\alpha"), ("M", 1, 1, "a chessboard", r"\alpha - 4\beta")]
for _name, _p, _q, _w, _e in CORNERS:
    _sum = 2 * (-1) ** _p + 2 * (-1) ** _q
    assert {4: r"\alpha + 4\beta", 0: r"\alpha", -4: r"\alpha - 4\beta"}[_sum] == _e


@figure("m2-07-square-net-of-orbitals", size=(FULL, 2.8), kind="drawing",
        alt="Three square nets of sixteen round orbitals. Gamma: all have a plus, energy alpha plus 4 beta. X: the columns are plus and minus in turn, energy alpha. M: plus and "
            "minus like a chessboard, energy alpha minus 4 beta.")
def net(c):
    page(c, FULL, 2.8)
    for i, (name, p, q, words, e) in enumerate(CORNERS):
        x0 = 1.1 + 4.35 * i
        for r in range(4):
            beads(c, x0, 2.05 + 0.8 * r, [(-1) ** (p * k + q * r) for k in range(4)], step=0.8, r=0.33)
            c.segment((x0 + 0.8 * r, 2.05), (x0 + 0.8 * r, 4.45), color="muted", width=0.9, layer=BACK)
        c.label((x0 + 1.2, 6.4), name, pos="center")
        say(c, x0 + 1.2, 5.6, words, color="mutedtext")
        c.label((x0 + 1.2, 0.9), e, pos="center")
