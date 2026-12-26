"""Q1, Chapter 14, fig:mis-what-pictures-show. Two states, N2 with 14 electrons and the ion with 13, and the function that connects them."""

from _q1_14 import FULL, INK, KINETIC, MINUS, PLUS, SQUARE, cloud, contours, electron, np, nucleus, page, text

from chb.figlib import figure

H = 2.65
T = np.linspace(-1, 1, 91)
Z, X = np.meshgrid(4.2 * T, 4.2 * T, indexing="ij")


def hill(z0):
    """A 2s and a 2p of one atom, mixed so that the large side points away from the other atom: a sketch of the highest filled orbital of N2."""
    r = np.hypot(Z - z0, X)
    out = 1 if z0 > 0 else -1
    return (0.62 * r + 0.8 * out * (Z - z0)) * np.exp(-1.75 * r)


F = hill(1.04) + hill(-1.04)
F[0, :] = F[-1, :] = F[:, 0] = F[:, -1] = 0
F /= abs(F).max()
assert np.allclose(F, F[::-1, :]) and F[45, 45] * F[45 + 22, 45] < 0


@figure("q1-14-what-pictures-show", size=(FULL, H), kind="graph",
        alt="Left a molecule of nitrogen with 14 electrons, right its ion with 13. An electron leaves on the way between them. Below the arrow is the function that connects both states, with two hills outside the nuclei and one of the other sign between them.")
def show(c):
    page(c, FULL, H)
    for x, n, words in ((1.95, 14, r"$\mathrm{N_2}$"), (11.5, 13, r"$\mathrm{N_2^+}$")):
        cloud(c, x, 4.0, 1.75, SQUARE, flat=0.72)
        for s in (-1, 1):
            nucleus(c, x + 0.55 * s, 4.0, 0.2, words="7+")
        text(c, x, 2.35, f"{n} electrons", INK)
        text(c, x, 5.95, words, INK, size="small")
        text(c, x, 0.5, "before" if n == 14 else "after", INK, size="small")
    c.arrow((4.0, 5.0), (9.45, 5.0), color=INK, width=1.6)
    electron(c, 7.6, 5.85, 0.17, INK)
    c.arrow((6.55, 5.12), (7.42, 5.72), color=KINETIC, width=1.2)
    text(c, 7.8, 5.85, "one electron leaves", INK, "right", gap=4)
    w = 3.9 * 4.2 / 3.4
    contours(c, F, (6.73 - w / 2, 3.0 - w / 2, w, w), PLUS, levels=(0.12, 0.3, 0.55))
    contours(c, -F, (6.73 - w / 2, 3.0 - w / 2, w, w), MINUS, levels=(0.12, 0.3, 0.55))
    for t, words in ((0, r"$-$" if F[45, 45] < 0 else "+"), (1.62, "+" if F[45, 45] < 0 else r"$-$"), (-1.62, "+" if F[45, 45] < 0 else r"$-$")):
        text(c, 6.73 + w / 2 * t / 4.2, 3.0, words, INK)
    text(c, 6.73, 0.5, "the difference of two states", INK, size="small")
