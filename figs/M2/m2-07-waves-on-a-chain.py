"""M2, Chapter 7, fig:rtb-waves. The orbitals of a long chain at the bottom, in the middle and at the top of its band. It moves: interactive/waves-on-a-chain."""

from _m2_bands import BAND, FULL, beads, figure, math, np, page, say


@figure("m2-07-waves-on-a-chain", size=(FULL, 2.9), kind="orbital",
        alt="Three rows with nine atoms each and a thin wave over each row. First row, k equal to 0: all orbitals have a plus. Second row, k equal to pi over 2a: plus, "
            "nothing, minus, nothing, and so on. Third row, k equal to pi over a: plus and minus change from atom to atom. The energies are alpha plus 2 beta, alpha and "
            "alpha minus 2 beta.")
def waves(c):
    page(c, FULL, 2.9)
    x0, d, n = 2.55, 1.0, 9
    say(c, 0.2, 6.85, "$k$", pos="right")
    say(c, 11.35, 6.85, "energy", pos="right")
    for y, t, name, energy, word in ((5.6, 0, "0", r"\alpha + 2\beta", "no node"), (3.55, math.pi / 2, r"\pi/2a", r"\alpha", "a node on each second atom"),
                                     (1.5, math.pi, r"\pi/a", r"\alpha - 2\beta", "a node between any two atoms")):
        beads(c, x0, y, [math.cos(t * j) for j in range(n)], step=d, r=0.4)
        s = np.linspace(-0.45, n - 0.55, 300)
        c.path([(x0 + d * u, y + 0.62 * math.cos(t * u)) for u in s], color=BAND, width=0.9)
        c.label((0.2, y), name, pos="right", gap=0)
        c.label((11.35, y), energy, pos="right", gap=0)
        say(c, x0 + 4 * d, y - 0.95, word, color="mutedtext")
    c.path([(x0, 4.55 + 1.9), (x0 + d, 4.55 + 1.9)], color="ink", width=0.8, arrow="<->")
    c.label((x0 + d / 2, 6.5), "a", pos="above", gap=2)
