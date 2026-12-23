"""Q1, Chapter 10, fig:ion-two-functions. The functions of two atoms at 2.5 bohr, their sum and their difference, along the axis."""

from _q1_10 import FULL, INK, MINUS, PLUS, atom, figure, frame, math, np, page, pair, proton, text, wave

H = 3.1
R = 2.5
assert math.isclose(sum(pair(z, R) for z in (-1e-9,)), 2 * atom(0, R / 2) / math.sqrt(2 * 1.4583), rel_tol=1e-4)


@figure("q1-10-two-atoms-two-functions", size=(FULL, H), kind="graph",
        alt="Four graphs along the line through the two protons. Top left, a pointed blue hill at proton A. Top right, the same hill at proton B. Bottom left, the sum: two blue points with a high saddle between them. Bottom right, the difference: a blue point at A and an orange one turned down at B, with zero in the middle.")
def four(c):
    page(c, FULL, H)
    rows = ((r"$\phi_\mathrm{A}$", lambda z: atom(z, -R / 2)), (r"$\phi_\mathrm{B}$", lambda z: atom(z, R / 2)),
            (r"$\psi_+$, the sum", lambda z: pair(z, R)), (r"$\psi_-$, the difference", lambda z: pair(z, R, -1)))
    xs = np.unique(np.concatenate([np.linspace(-5, 5, 241), [-R / 2, R / 2, 0]]))
    for i, (name, g) in enumerate(rows):
        x0, y0 = 0.3 + 6.6 * (i % 2), (4.75, 1.55)[i // 2]
        f = frame(c, (-5, 5), (0, 0.72), (x0, y0, x0 + 6.2, y0 + 2.6))
        c.segment(f(-5, 0), f(5, 0), color=INK, width=0.6)
        wave(c, [f(x, g(x)) for x in xs], y0)
        for s, n in ((-1, "A"), (1, "B")):
            p = f(s * R / 2, 0)
            proton(c, *p, 0.11)
            if i != 3 or s < 0:
                text(c, p[0], p[1] - 0.1, n, pos="below", gap=2)
            else:
                text(c, p[0] + 0.1, p[1], n, pos="above right", gap=2)
        text(c, x0 + 0.1, y0 + 2.35, name, pos="right", gap=0, size="small")
    p = (0.3 + 6.6 + 3.1, 1.55)
    c.segment((p[0], p[1] - 0.95), (p[0], p[1] + 1.9), color=INK, width=0.7, dash="dashed")
    text(c, p[0] - 0.05, p[1] - 0.75, "zero", pos="left", gap=2)
    text(c, 7.2, 2.0, "plus", PLUS, "right", gap=0)
    text(c, 12.95, 1.0, "minus", MINUS, "left", gap=0)
