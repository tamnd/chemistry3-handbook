"""Q2, Chapter 4, fig:min-check-which-way. Three wrong shapes of water with their forces.

The arrows come from a spring model of water (two springs for the bonds and one for the angle), not from a calculation of the electrons. The mistakes are drawn large.
"""
from _q2_04 import FULL, STRUT, figure, math, np, page, water


def shape(r1, r2, theta):
    a = math.radians(theta) / 2
    return np.array([[0, 0, 0], [r1 * math.sin(a), -r1 * math.cos(a), 0], [-r2 * math.sin(a), -r2 * math.cos(a), 0]])


def force(xyz, bond=1.0, bend=2600.0, best=(95.8, 104.5)):
    def energy(p):
        a, b = p[1] - p[0], p[2] - p[0]
        t = math.acos(a @ b / np.linalg.norm(a) / np.linalg.norm(b))
        return 0.5 * bond * sum((np.linalg.norm(v) - best[0]) ** 2 for v in (a, b)) + 0.5 * bend * (t - math.radians(best[1])) ** 2
    f = np.zeros((3, 3))
    for i in range(3):
        for j in range(2):
            d = np.zeros((3, 3))
            d[i, j] = 1e-4
            f[i, j] = -(energy(xyz + d) - energy(xyz - d)) / 2e-4
    return f


@figure("q2-04-check-which-way", size=(FULL, 1.95), kind="drawing",
        alt="Three water molecules with the letters A, B and C. In A the two arrows at the hydrogen atoms point at right angles to the bonds, towards each other. In B the arrow at one hydrogen atom points along the bond to the oxygen atom. In C the arrow at one hydrogen atom points along the bond, away from the oxygen atom.")
def drawing(c):
    page(c, FULL, 1.95)
    for x, name, p, k in ((2.4, "A", shape(95.8, 95.8, 140), 0.052), (6.75, "B", shape(125, 95.8, 104.5), 0.025), (11.1, "C", shape(68, 95.8, 104.5), 0.036)):
        f = force(p)
        assert np.abs(f.sum(axis=0)).max() < 1e-5
        water(c, (x, 2.6), p, scale=0.0185, forces=f, k=k, push=0.04)
        c.text((x - 1.75, 4.55), STRUT + name, gap=0)
