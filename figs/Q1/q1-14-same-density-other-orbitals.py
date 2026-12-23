"""Q1, Chapter 14, fig:mis-same-density-other-orbitals. The double bond of ethene: sigma and pi, two bent orbitals, and one density."""

from _q1_14 import FULL, INK, MINUS, PLUS, SQUARE, contours, math, np, page, read, text

from chb.figlib import figure

H = 3.6
K = 3.75 / H                                                     # the drawing is made for 3.75 inches and set a little smaller
R = read("ethene")
N = round(math.sqrt(len(R)))
Z = {k: np.array([r[k] for r in R]).reshape(N, N).T for k in ("x_angstrom", "z_angstrom", "bent1", "bent2")}
assert abs(Z["x_angstrom"][-1, 0] - 1.8) < 1e-6 and abs(Z["z_angstrom"][0, -1] - 1.8) < 1e-6
UP, DOWN = Z["bent1"], Z["bent2"]
SIGMA, PI = (UP + DOWN) / math.sqrt(2), (UP - DOWN) / math.sqrt(2)
if np.abs(SIGMA[N // 2, N // 2]) < np.abs(PI[N // 2, N // 2]):
    SIGMA, PI, DOWN = PI, SIGMA, -DOWN
assert np.allclose(UP**2 + DOWN**2, SIGMA**2 + PI**2)
assert abs(PI[N // 2, N // 2]) < 1e-3


def rim(z):
    z = z.copy()
    z[0, :] = z[-1, :] = z[:, 0] = z[:, -1] = 0
    return z


@figure("q1-14-same-density-other-orbitals", size=(FULL, H), kind="orbital",
        alt="Two rows, cut upright through the two carbon atoms of ethene. Above a sigma orbital between the atoms and a pi orbital with lobes of opposite sign above and below. Under them two equal orbitals, one bent upward and one bent downward. From each row an arrow leads to the same picture of the density.")
def ethene(c):
    page(c, K * FULL, K * H)
    w = 3.6
    top = max(np.abs(q).max() for q in (SIGMA, PI, UP, DOWN))
    d = SIGMA**2 + PI**2
    for i, (pair, names) in enumerate((((SIGMA, PI), (r"$\sigma$", r"$\pi$")), ((UP, DOWN), ("bent upward", "bent downward")))):
        y = 6.75 - 4.55 * i
        for j, (g, words) in enumerate(zip(pair, names)):
            box = (0.4 + 4.0 * j, y - w / 2, w, w)
            if (i, j) != (0, 1) and g.sum() < 0:
                g = -g                                           # the large lobe has the plus sign
            if i == 0 and j == 1 and g[N // 2, 3 * N // 4] < 0:
                g = -g
            contours(c, rim(g / top), box, PLUS)
            contours(c, rim(-g / top), box, MINUS)
            text(c, box[0] + w / 2, y + 0.5 * w + 0.15, words, INK, size="small")
            for sign, s in ((1, "+"), (-1, r"$-$")):
                q = sign * g
                if q.max() > 0.25 * top and (sign == 1 or (i, j) == (0, 1)):
                    m = np.unravel_index(q.argmax(), q.shape)
                    text(c, box[0] + w * (0.5 if i == 0 else m[0] / (N - 1)), box[1] + w * m[1] / (N - 1), s, INK)
        contours(c, rim(d / d.max()), (9.6, y - w / 2, w, w), SQUARE)
        text(c, 11.4, y + 0.5 * w + 0.15, "both densities", INK, size="small")
        text(c, 9.1, y, r"$\rightarrow$", INK, size="small")
        for x0 in (0.4, 4.4, 9.6):
            for s in (-1, 1):
                c.circle((x0 + w / 2 + s * 0.6695 / 3.6 * w, y), 0.07, n=24, color=INK, fill=INK)
