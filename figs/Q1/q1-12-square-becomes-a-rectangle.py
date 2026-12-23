"""Q1, Chapter 12, fig:huc-square-becomes-a-rectangle. Levels of the ring of four against d, and the gain of square and hexagon."""

from _q1_12 import FULL, GAIN, KINETIC, STRUT, frame, np, page

from chb.figlib import figure


def of_ring(n, d, electrons):
    """The levels and the sum of x of a ring whose bonds are 1 + d and 1 - d by turns."""
    a = np.zeros((n, n))
    for i in range(n):
        a[i, (i + 1) % n] = a[(i + 1) % n, i] = 1 + d if i % 2 == 0 else 1 - d
    x = np.sort(np.linalg.eigvalsh(a))[::-1]
    return x, 2 * x[: electrons // 2].sum()


@figure("q1-12-square-becomes-a-rectangle", size=(FULL, 2.95), kind="graph",
        alt="Left, the numbers x of the ring of four against d from 0 to 0.5, with 2 at the bottom. The lowest and the highest level stay at 2 and minus 2. The two "
            "levels at zero part: one falls to x is 1, the other rises to minus 1. Right, the gain against d: a straight line 4d for the square and a curve that "
            "starts flat for the hexagon.")
def rectangle(c):
    page(c, FULL, 2.95)
    d = np.linspace(0, 0.5, 60)
    for v in (0.1, 0.3, 0.5):
        x, e = of_ring(4, v, 4)
        assert np.allclose(x, (2, 2 * v, -2 * v, -2)) and abs(e - 4 * (1 + v)) < 1e-9
        assert abs(of_ring(6, v, 6)[1] - 4 - 4 * np.sqrt(1 + 3 * v * v)) < 1e-9
    f = frame(c, (0, 0.5), (2.3, -2.3), (1.1, 1.05, 5.5, 6.4))
    ys = (2, 1, 0, -1, -2)
    f.axes("d", "x", "", "", xticks=(0, 0.25, 0.5), yticks=ys, yticklabels=[str(y).replace("-", "{-}") for y in ys])
    for sign, colour in ((1, GAIN), (-1, KINETIC)):
        f.curve((d, 2 * sign * d), color=colour, width=1.8)
        f.curve((d, 0 * d + 2 * sign), color="ink", width=1.4)
    c.label(tuple(f(0.36, 0.72)), "2d", pos="below left", color=GAIN, gap=4, halo=True)
    c.label(tuple(f(0.36, -0.72)), "{-}2d", pos="above left", color=KINETIC, gap=4, halo=True)
    g = frame(c, (0, 0.5), (0, 2.2), (8.1, 1.05, 12.4, 6.4))
    g.axes("d", r"\text{gain}/|\beta|", "", "", xticks=(0, 0.25, 0.5), yticks=(0, 0.5, 1, 1.5, 2))
    g.curve((d, 4 * d), color=GAIN, width=1.8)
    g.curve((d, 4 * np.sqrt(1 + 3 * d * d) - 4), color="ink", width=1.8, dash="dashed")
    c.text(tuple(g(0.27, 1.28)), STRUT + "square", pos="left", gap=3, color=GAIN)
    c.text(tuple(g(0.33, 0.35)), STRUT + "hexagon", pos="below right", gap=0)
