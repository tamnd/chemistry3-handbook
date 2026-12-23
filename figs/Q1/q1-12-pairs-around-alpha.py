"""Q1, Chapter 12, fig:huc-pairs-around-alpha. The levels of naphthalene and azulene, with an arc for each pair."""

from _q1_12 import AZUL, BACK, FULL, NAPH, SQUARE, levels, lines, np, num, page, solve

from chb.figlib import figure

AZULENE = (2.310, 1.652, 1.356, 0.887, 0.477, -0.400, -0.738, -1.579, -1.869, -2.095)


@figure("q1-12-pairs-around-alpha", size=(FULL, 3.35), kind="energy-profile",
        alt="Left, ten levels of naphthalene at plus and minus 2.303, 1.618, 1.303, 1 and 0.618; violet arcs join each level with its partner at the same distance from alpha. Right, ten levels of "
            "azulene from 2.31 to minus 2.095, without arcs, for no two have the same distance.")
def pairs(c):
    page(c, FULL, 3.35)
    y0, s = 4.75, 1.5
    c.segment((0.9, y0), (13.0, y0), color="muted", width=0.7, dash="dashed", layer=BACK)
    c.label((0.85, y0), r"\alpha", pos="left", gap=3)
    x = solve(10, NAPH)[0]
    assert np.allclose(x, -x[::-1]) and np.allclose(x[:5], (2.303, 1.618, 1.303, 1, 0.618), atol=0.0006)
    levels(c, 4.4, y0, s, x, 10, w=1.0, h=0.34, names=num)
    for v in x[:5]:
        t = np.linspace(-np.pi / 2, np.pi / 2, 40)
        c.path(np.stack([3.8 - (0.35 + 0.95 * v) * np.cos(t), y0 + s * v * np.sin(t)], axis=1), color=SQUARE, width=1.0)
    a = solve(10, AZUL)[0]
    assert np.allclose(a, AZULENE, atol=0.0006) and min(abs(u + v) for u in a for v in a) > 0.05
    levels(c, 9.9, y0, s, a, 10, w=1.0, h=0.34, names=num)
    lines(c, 4.4, 0.55, "naphthalene")
    lines(c, 9.9, 0.55, "azulene")
