"""Q2, Chapter 2, fig:lev-density. The density of water in the plane of its nuclei by HF/STO-3G, as dots, and in boxes. The density comes from the integrals in data/Q2/water-ladder."""
from _q2_02 import FULL, HYBRID, INK, SLOPE, STRUT, card, figure, lines, np, page, table, tint

PLACES = np.array([(0, -0.143225816552), (1.638036840407, 1.136548822547), (-1.638036840407, 1.136548822547)])          # O, H, H in bohr, the shape of the data
O1 = ((130.7093200, 23.8088610, 6.4436083), (0.15432897, 0.53532814, 0.44463454))
O2 = ((5.0331513, 1.1695961, 0.3803890), (-0.09996723, 0.39951283, 0.70011547), (0.15591627, 0.60768372, 0.39195739))
H1 = ((3.42525091, 0.62391373, 0.16885540), (0.15432897, 0.53532814, 0.44463454))


def waves(x, y):
    """The seven functions of STO-3G at places of the plane, in the order of functions.csv: O 1s, 2s, 2px, 2py, 2pz, H 1s, H 1s."""
    def s(at, exps, c):
        r2 = (x - at[0]) ** 2 + (y - at[1]) ** 2
        return sum(k * (2 * a / np.pi) ** 0.75 * np.exp(-a * r2) for a, k in zip(exps, c, strict=True))

    def p(along):
        r2 = (x - PLACES[0][0]) ** 2 + (y - PLACES[0][1]) ** 2
        return along * sum(k * (128 * a ** 5 / np.pi ** 3) ** 0.25 * np.exp(-a * r2) for a, k in zip(O2[0], O2[2], strict=True))

    return np.array([s(PLACES[0], *O1), s(PLACES[0], O2[0], O2[1]), p(x - PLACES[0][0]), p(y - PLACES[0][1]), 0 * x, s(PLACES[1], *H1), s(PLACES[2], *H1)])


def cloud():
    """The matrix of the cloud at the end of the rounds."""
    s, h, eri = np.zeros((7, 7)), np.zeros((7, 7)), np.zeros((7, 7, 7, 7))
    for r in table("water-ladder", "one-electron"):
        a, b = int(r["a"]) - 1, int(r["b"]) - 1
        s[a, b] = s[b, a] = float(r["overlap"])
        h[a, b] = h[b, a] = float(r["motion_Eh"]) + float(r["nuclei_Eh"])
    for r in table("water-ladder", "two-electron"):
        a, b, c, d = (int(r[k]) - 1 for k in "abcd")
        for i, j, k, m in ((a, b, c, d), (b, a, c, d), (a, b, d, c), (b, a, d, c), (c, d, a, b), (d, c, a, b), (c, d, b, a), (d, c, b, a)):
            eri[i, j, k, m] = float(r["value_Eh"])
    w, u = np.linalg.eigh(s)
    x, p = u @ np.diag(w ** -0.5) @ u.T, np.zeros((7, 7))
    for _ in range(60):
        f = h + np.einsum("abcd,cd->ab", eri, p) - 0.5 * np.einsum("acbd,cd->ab", eri, p)
        e, c = np.linalg.eigh(x @ f @ x)
        o = (x @ c)[:, :5]
        p = 2 * o @ o.T
    assert abs(e[0] + 20.2629) < 0.001 and abs(np.sum(p * s) - 10) < 1e-9
    return p


@figure("q2-02-one-number-for-each-place", size=(FULL, 2.7), kind="drawing",
        alt="Left, a cloud of dots in the shape of a water molecule, dense around the oxygen and less dense around the two hydrogens. Right, the same cloud cut into square boxes, darker where the density is larger. "
            "An arrow leads from one box to the words: density in, energy of this box out. Under it stands: add all boxes.")
def density(c):
    page(c, FULL, 2.7)
    p, rng, k = cloud(), np.random.default_rng(7), 0.72

    def rho(x, y):
        w = waves(x, y)
        return np.einsum("ab,a...,b...->...", p, w, w)

    left, right = np.array((2.35, 3.1)), np.array((7.0, 3.1))
    n = 0
    while n < 900:
        x, y = rng.uniform(-3.1, 3.1), rng.uniform(-2.9, 3.6)
        if rng.uniform(0, 0.5) < min(float(rho(np.array(x), np.array(y))), 0.5):
            c.point(left + k * np.array((x, y - 0.35)), color=INK, r=0.55)
            n += 1
    side = 0.5
    grid = np.arange(-3, 3, side)
    for x in grid:
        for y in grid + 0.5:
            d = float(rho(np.array(x + side / 2), np.array(y + side / 2)))
            a, b = right + k * np.array((x, y - 0.35)), right + k * np.array((x + side, y + side - 0.35))
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color="light", width=0.4, fill=tint(HYBRID, max(0.25, 1 - 0.75 * min(d / 0.5, 1) ** 0.6)))
    a, b = right + k * np.array((1.5, 1.15)), right + k * np.array((2.0, 1.65))
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=INK, width=1.4)
    c.arrow((b[0] + 0.05, (a[1] + b[1]) / 2), (9.75, (a[1] + b[1]) / 2), color=INK, width=1.1)
    card(c, 9.85, 2.75, 13.2, 5.1, color=SLOPE, width=1.0)
    lines(c, 11.52, 4.6, "one box:", "density in,", "a share of the", "energy out", color=INK)
    lines(c, 11.52, 2.05, "add all boxes", color=SLOPE)
    c.text((2.35, 6.3), STRUT + "the density")
    c.text((7.0, 6.3), STRUT + "the same in boxes")
    lines(c, 2.35, 0.45, "in the plane of the nuclei", color="muted", size="small")
