"""Q1, Chapter 10, fig:ion-three-areas. The square of one function, the product of two, and the product times the pull, at 2 bohr."""

from _q1_10 import FULL, INK, ION, PLUS, POTENTIAL, SQUARE, area, atom, figure, frame, math, np, page, proton, text

H = 3.5
R = 2.0
S, K = ION.parts(R)[0], -ION.parts(R)[4] / 2                      # overlap; the pull of one proton on the product
assert round(S, 3) == 0.586 and round(2 * K, 3) == 0.812
assert math.isclose(S * (1 / R - 0.5) - (1 + R) * math.exp(-R), -0.406, abs_tol=5e-4)


@figure("q1-10-three-areas", size=(FULL, H), kind="graph",
        alt="Three graphs under each other along the line through the protons A and B. Top, a sharp purple peak at A. Middle, a lower blue shape that is flat between the protons and falls outside of them, drawn five times as high. Bottom, a green shape under the line with two deep points at the protons.")
def three(c):
    page(c, FULL, H)
    g = (lambda z: atom(z, -R / 2) ** 2, lambda z: atom(z, -R / 2) * atom(z, R / 2),
         lambda z: -atom(z, -R / 2) * atom(z, R / 2) * (1 / max(abs(z + R / 2), 1e-6) + 1 / max(abs(z - R / 2), 1e-6)))
    rows = ((5.95, 2.35, 7.2, SQUARE, r"$\phi_\mathrm{A}^2$", "in all space: 1", ""),
            (3.55, 1.7, 36.0, PLUS, r"$\phi_\mathrm{A}\phi_\mathrm{B}$", f"in all space: {S:.3f}", "drawn 5 times as high"),
            (2.55, 2.0, 5.6, POTENTIAL, r"$-\phi_\mathrm{A}\phi_\mathrm{B}\left(\frac{1}{r_\mathrm{A}} + \frac{1}{r_\mathrm{B}}\right)$", rf"in all space: $-{2 * K:.3f}$ hartree", "deepest at the protons"))
    xs = np.unique(np.concatenate([np.linspace(-4, 4, 401), [-1, 1]]))
    for (y, high, scale, col, name, what, more), fun in zip(rows, g, strict=True):
        down = col == POTENTIAL
        f = frame(c, (-4, 4), (0, 1), (0.3, y, 7.9, y + 1))
        pts = [f(x, max(-high, min(high, fun(x) * scale))) for x in xs]
        area(c, [f(-4, 0), *pts, f(4, 0)], col, 0.8)
        c.path(pts, color=col, width=1.6)
        c.segment(f(-4, 0), f(4, 0), color=INK, width=0.6)
        for z, n in ((-1, "A"), (1, "B")):
            proton(c, *f(z, 0), 0.1)
            if not down:
                text(c, *(f(z, 0) - np.array([0, 0.1])), n, pos="below", gap=1)
        top = y - 0.55 if down else y + 1.5
        text(c, 8.4, top, name, pos="right", gap=0, size="small")
        text(c, 8.4, top - (0.75 if down else 0.55), what, pos="right", gap=0)
        if more:
            text(c, 8.4, top - (1.2 if down else 1.0), more, "#6B7280", "right", gap=0)
