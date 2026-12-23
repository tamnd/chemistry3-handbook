"""A2, Chapter 7, fig:shi-other-count. The tub of cyclooctatetraene, [18]annulene, and its ion with two extra electrons."""

from _a2_07 import FULL, STRUT, annulene, figure, np, page

from chb.figlib import models


def tub():
    """The eight carbon atoms of a tub with four double bonds, in angstroms: a model shape with D2d symmetry, solved for bonds of 1.34 and
    1.47 and angles of 126 degrees."""
    # atoms k have the angle phi or 90 - phi in a quarter, and the height +h or -h in pairs
    best = None
    for h in np.linspace(0.2, 0.6, 401):
        # double bonds at the same height, single bonds between the heights
        half = 1.34 / 2
        far = np.sqrt(1.47 ** 2 - 4 * h * h)              # length of the single bond on the page
        d = half + far / np.sqrt(2)                       # the double bonds lie on the four sides of a square with cut corners
        pts = []
        for k in range(4):
            a = np.pi / 2 * k
            u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
            for side in (-half, half):
                p = d * u + side * v
                pts.append((p[0], h if k % 2 else -h, p[1]))
        q = np.array(pts)
        e, f = q[0] - q[1], q[2] - q[1]
        angle = np.degrees(np.arccos(e @ f / np.linalg.norm(e) / np.linalg.norm(f)))
        if best is None or abs(angle - 126) < best[0]:
            best = (abs(angle - 126), q)
    assert best[0] < 0.5, best
    return best[1]


@figure("a2-07-problem-three-rings", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Three rings. The first is a ring of eight carbon atoms with four double bonds, bent like a tub. The second is the large flat ring of "
            "eighteen carbon atoms with its hydrogens. The third is the same large ring in square brackets with the charge two minus.")
def rings(c):
    page(c, FULL, 2.35)
    q = tub()
    seen = 0.85 * models.view(q, 10, 27)[:, :2] + np.array([2.05, 3.3])
    for k in range(8):
        a, b = seen[k], seen[(k + 1) % 8]
        c.segment(a, b, color="ink", width=1.4)
        if k % 2 == 0:
            m = seen.mean(axis=0)
            u = (b - a) / np.linalg.norm(b - a)
            n = np.array([-u[1], u[0]])
            n = n if n @ (m - a) > 0 else -n
            c.segment(a + 0.14 * n + 0.1 * u, b + 0.14 * n - 0.1 * u, color="ink", width=1.1)
    annulene(c, 6.35, 3.3, 0.54)
    annulene(c, 10.85, 3.3, 0.54)
    for x, s in ((8.72, 1), (12.98, -1)):
        c.path([(x + 0.2 * s, 5.6), (x, 5.6), (x, 1.0), (x + 0.2 * s, 1.0)], color="ink", width=1.0)
    c.text((13.22, 5.6), "$2-$")
    for x, words in ((2.05, "tub"), (6.35, "18 electrons"), (10.85, "20 electrons")):
        c.text((x, 0.35), STRUT + words, color="mutedtext")
