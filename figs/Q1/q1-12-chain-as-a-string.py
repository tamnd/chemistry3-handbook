"""Q1, Chapter 12, fig:huc-chain-as-a-string. The first four functions of a chain of six atoms on the tones of a string."""

from _q1_12 import BACK, FULL, MAIN, MINUS, PLUS, STRUT, chain, np, page, solve, tint

from chb.figlib import figure

VALUES = (1.802, 1.247, 0.445, -0.445)


@figure("q1-12-chain-as-a-string", size=(FULL, 3.5), kind="graph",
        alt="Four rows. In each row six bars stand at six atoms and a thin sine curve passes through their ends; the curve is zero one step outside the first and "
            "the last atom. From the lowest row up the curve has no zero place between the atoms, then one, two and three. The numbers x are 1.802, 1.247, 0.445 "
            "and minus 0.445.")
def string(c):
    page(c, FULL, 3.5)
    x, _ = solve(6, chain(6))
    assert np.allclose(x[:4], VALUES, atol=0.0006)
    x0, step = 1.0, 1.15
    t = np.linspace(0, 7, 200)
    for j in range(1, 5):
        y = 1.75 + 2.0 * (j - 1)
        f = lambda r, j=j: np.sqrt(2 / 7) * np.sin(j * np.pi * r / 7)
        c.segment((x0, y), (x0 + 7 * step, y), color="ink", width=0.9)
        for r in (0, 7):
            c.segment((x0 + r * step, y - 0.85), (x0 + r * step, y + 0.85), color="muted", width=1.6)
        c.path(np.stack([x0 + step * t, y + 1.45 * f(t)], axis=1), color="muted", width=0.9)
        for r in range(1, 7):
            v = 1.45 * f(r)
            colour = PLUS if v > 0 else MINUS
            a = x0 + r * step
            c.polygon([(a - 0.17, y), (a + 0.17, y), (a + 0.17, y + v), (a - 0.17, y + v)], color=colour, width=0.8, fill=tint(colour, 0.6), layer=MAIN)
        for r in range(1, j):
            c.circle((x0 + 7 * step * r / j, y), 0.07, color="ink", width=0.9, fill="white", layer=MAIN)
        c.label((x0 + 7 * step + 0.4, y + 0.24), "x = " + str(VALUES[j - 1]).replace("-", "{-}"), pos="right", gap=0)
        c.text((x0 + 7 * step + 0.4, y - 0.28), STRUT + ("no zero place", "one zero place", "two zero places", "three zero places")[j - 1], pos="right", gap=0, color="muted")
    for r in range(8):
        c.label((x0 + r * step, 0.42), str(r), pos="center", size="footnotesize", tick=True, color="muted" if r in (0, 7) else "ink")
    c.text((x0 + 7 * step + 0.4, 0.42), STRUT + "place of the atom", pos="right", gap=0, size="footnotesize")
    c.segment((x0, 0.68), (x0 + 7 * step, 0.68), color="light", width=0.6, layer=BACK)
