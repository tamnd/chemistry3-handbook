"""Q1, Chapter 11, fig:pic-mix-by-hand. The corners of the best mixture, and the energy of all mixtures at three distances."""

from _q1_11 import FULL, GREY, H2, INK, MIXED, ev, figure, frame, line, math, np, page, row, sheet, text, upright

H = 3.0


def mixture(R, z):
    """The energy (from two free atoms, in eV) of AB + BA + ionic (AA + BB), as a function of the ionic number."""
    S, a, b, A, J, L, K = H2.areas(R, z)
    cc, ii, ci = 4 * a + 4 * S * b + 2 * J + 2 * K, 4 * a + 4 * S * b + 2 * A + 2 * K, 4 * (S * a + b) + 4 * L
    n, m = 2 + 2 * S * S, 4 * S
    return lambda v: ev((cc + 2 * v * ci + v * v * ii) / (n + 2 * v * m + v * v * n) + 1 / R)


CURVES = {}
for name in ("1.4", "2.5", "6"):
    r = row("curves", "R_bohr", name)
    z, best = float(r["zeta_mixed"]), float(r["ionic_over_covalent_size"])
    g = CURVES[name] = mixture(float(name), z), best
    assert abs(g[0](best) - ev(float(r["E_mixed_size"]))) < 1e-5 and abs(g[0](1) - ev(H2.orbitals(float(name), z))) < 1e-9
    assert abs(g[0](0) - ev(H2.atoms(float(name), z))) < 1e-9


@figure("q1-11-mix-by-hand", size=(FULL, H), kind="graph",
        alt="Left, a sheet with two large discs on the corners with one electron at each atom and two small ones of weight 0.26 on the others. Right, the energy against the weight of the ionic terms, from 1, the first picture, to 0, the second one. At 1.4 bohr the curve is lowest, at minus 4.0, near 0.26. At 2.5 bohr it is lowest near 0.19. At 6 bohr it falls from 5.6 to zero at the end of the second picture.")
def mix(c):
    page(c, FULL, H)
    best = CURVES["1.4"][1]
    sheet(c, 0.8, 2.25, 3.0, (best, best, 1, 1), ("0.26", "0.26", "1", "1"))
    text(c, 2.3, 5.75, "best at 1.4 bohr", MIXED, size="small", gap=0)
    text(c, 2.3, 1.2, "electron 1 to the right,", gap=0)
    text(c, 2.3, 0.8, "electron 2 upwards", gap=0)
    f = frame(c, (0, 1), (-5, 6), (5.9, 1.55, 11.6, 6.5))
    upright(c, f, (-4, -2, 0, 2, 4, 6), name="E")
    c.path([f(0, -5), f(1, -5)], color=INK, width=0.5)
    for t in (0, 0.25, 0.5, 0.75, 1):
        c.tick(f(t, -5), (0, 1))
        text(c, *f(t, -5), f"{1 - t:g}", pos="below", gap=3)
    text(c, *f(0.5, -5) - np.array([0, 0.78]), "weight of the ionic terms", gap=0)
    text(c, *f(0, -5) - np.array([0, 1.18]), "first picture", "#A21CAF", gap=0)
    text(c, *f(1, -5) - np.array([0, 1.18]), "second picture", "#15803D", gap=0)
    c.segment(f(0, 0), f(1, 0), color=GREY, width=0.9, dash="dashed")
    for name, (g, low) in CURVES.items():
        line(c, f, lambda t, g=g: g(1 - t), 0, 1, INK, 1.7, n=120)
        c.point(f(1 - low, g(low)), color=MIXED, r=3.0)
        text(c, *f(1, g(0)), f"{name} bohr", pos="right", gap=6, size="small")
    assert math.isclose(CURVES["6"][0](1), 5.6, abs_tol=0.2)
