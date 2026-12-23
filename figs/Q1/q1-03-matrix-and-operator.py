"""Q1, Chapter 3, fig:ope-matrix-and-operator. Four beads and a table of numbers; and, with beads without end, a curve and an operator."""

from _q1_03 import HBAR2, INK, MINUS, PLUS, W95, GREY, graph, hard, line, math, np, page, text, wave

from chb.figlib import figure

H = 2.35
A = 0.2                                                         # nm between two beads
T = np.array([[2, -1, 0, 0], [-1, 2, -1, 0], [0, -1, 2, -1], [0, 0, -1, 2]], float)
IN = np.array([math.sin(math.pi * x) for x in (0.2, 0.4, 0.6, 0.8)])
OUT = T @ IN * HBAR2 / A ** 2
low = np.linalg.eigvalsh(T)[0] * HBAR2 / A ** 2
assert round(low, 3) == 0.364 and np.allclose(OUT, low * IN)


def beads(c, x0, x1, base, values, scale):
    hard(c, x0, x1, base - 0.15, base + 1.7, w=0.1)
    for k, v in enumerate(values):
        x = x0 + (x1 - x0) * 0.2 * (k + 1)
        c.segment((x, base), (x, base + scale * v), color=PLUS, width=1.4)
        c.circle((x, base + scale * v), 0.08, color=PLUS, fill=PLUS)
    line(c, x0, x1, base)


@figure("q1-03-matrix-and-operator", size=(W95, H), kind="drawing",
        alt="Two halves. Left: four beads of different heights in a box, an arrow through a table of four rows and four columns, and four lower beads. Right: a smooth hill in a box, an arrow through the operator T, and a "
            "lower smooth hill.")
def both(c):
    page(c, W95, H)
    beads(c, 0.35, 2.45, 3.7, IN, 1.35)
    beads(c, 0.35, 2.45, 0.75, OUT, 1.35)
    c.arrow((1.4, 3.4), (1.4, 2.65), color=INK, width=1.1)
    x0, y0, d = 3.25, 2.05, 0.62
    for r in range(4):
        for k in range(4):
            v = int(T[r, k])
            text(c, x0 + d * k, y0 + 0.47 * (3 - r), str(v).replace("-", "$-$"), INK if v else GREY)
    for x, s in ((x0 - 0.4, 1), (x0 + 3 * d + 0.4, -1)):
        c.path([(x + 0.12 * s, y0 + 1.75), (x, y0 + 1.6), (x, y0 - 0.18), (x + 0.12 * s, y0 - 0.33)], color=INK, width=0.9)
    text(c, x0 + 1.5 * d, 1.2, r"$\times\;0.952$ eV", INK)
    text(c, 1.4, 5.65, "a list goes in", INK)
    text(c, 1.4, 0.25, "a list comes out", INK)
    c.arrow((5.75, 2.9), (7.2, 2.9), color=MINUS, width=1.4)
    text(c, 6.47, 3.45, "more beads", MINUS)
    a, b = 8.0, 10.6
    for base, k in ((3.7, 1.35), (0.75, 1.35 * 0.376)):
        hard(c, a, b, base - 0.15, base + 1.7, w=0.1)
        wave(c, graph(lambda u: math.sin(math.pi * u), a, b, base, k), base)
    c.arrow((9.3, 3.4), (9.3, 2.65), color=INK, width=1.1)
    text(c, 11.0, 3.02, r"$-\dfrac{\hbar^2}{2m_\mathrm{e}}\,\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}$", INK, "center", gap=0)
    text(c, 9.3, 5.65, "a curve goes in", INK)
    text(c, 9.3, 0.25, "a curve comes out", INK)
