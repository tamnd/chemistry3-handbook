"""Q1, Chapter 14, fig:mis-turn-the-orbitals. An s and a p orbital, turned by 0 and by 45 degrees; the sum of the two densities stays."""

from _q1_14 import FULL, INK, MINUS, PLUS, SQUARE, contours, math, np, page, text

from chb.figlib import figure

H = 3.6
K = 3.75 / H                                                     # the drawing is made for 3.75 inches and set a little smaller
N, SPAN = 80, 6.0                                                 # points of the table, and half the width of the cut in bohr
T = np.linspace(-SPAN, SPAN, N + 1)
Z, X = np.meshgrid(T, T, indexing="ij")
R = np.hypot(Z, X)
S, P = R * np.exp(-R) / math.sqrt(3 * math.pi), Z * np.exp(-R) / math.sqrt(math.pi)      # Slater functions with n = 2 and the exponent 1, normalized
TOP = max(S.max(), P.max())


def pair(deg):
    a = math.radians(deg)
    return math.cos(a) * S + math.sin(a) * P, -math.sin(a) * S + math.cos(a) * P


def rim(z):
    """Zero on the edge, so that every line closes."""
    z = z.copy()
    z[0, :] = z[-1, :] = z[:, 0] = z[:, -1] = 0
    return z


A, B = pair(45)
assert np.allclose(A**2 + B**2, S**2 + P**2)
step = (2 * SPAN / N) ** 2
assert abs(2 * math.pi * sum(0.5 * abs(X.ravel()) * (P**2).ravel()) * step - 1) < 0.01


@figure("q1-14-turn-the-orbitals", size=(FULL, H), kind="orbital",
        alt="Two rows of three pictures. At 0 degrees a round s orbital and a p orbital with two lobes, and their density together. At 45 degrees two equal lopsided orbitals that point in opposite directions, and the same density together.")
def turn(c):
    page(c, K * FULL, K * H)
    w = 3.55
    for j, words in enumerate(("first orbital", "second orbital", "both densities")):
        text(c, 3.35 + 4.2 * j, 9.1, words, INK, size="small")
    for i, deg in enumerate((0, 45)):
        y = 6.6 - 4.3 * i
        text(c, 0.75, y, rf"${deg}^\circ$", INK, size="small")
        a, b = pair(deg)
        for j, f in enumerate((a, b)):
            box = (3.35 + 4.2 * j - w / 2, y - w / 2, w, w)
            contours(c, rim(f / TOP), box, PLUS)
            contours(c, rim(-f / TOP), box, MINUS)
            for sign, words in ((1, "+"), (-1, r"$-$")):
                g = sign * f
                if g.max() > 0.3 * TOP:
                    m = np.unravel_index(g.argmax(), g.shape) if not (i == 0 and j == 0) else (N // 2, N // 2)
                    text(c, box[0] + w * m[0] / N, box[1] + w * m[1] / N, words, INK)
        d = a**2 + b**2
        contours(c, rim(d / d.max()), (3.35 + 8.4 - w / 2, y - w / 2, w, w), SQUARE, levels=(0.05, 0.24, 0.6))
        text(c, 5.45, y, "and", INK)
        text(c, 9.65, y, r"$\rightarrow$", INK, size="small")
