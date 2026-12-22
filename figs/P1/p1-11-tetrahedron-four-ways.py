"""P1, Chapter 11, fig:sha-tetrahedron-four-ways. One molecule of methane, drawn in four ways."""

import numpy as np

from chb.figlib import FULL, elements, figure, models, molecules, tint

METHANE = molecules.structure("structures/methane.yaml")
RADIUS = {"H": 1.10, "C": 1.70}                             # angstroms, a rounded choice for the drawing; the text prints no radius


@figure("p1-11-tetrahedron-four-ways", size=(FULL, 1.75), panels=4, share=False, kind="structure",
        alt="Methane in four ways: a cross of letters and lines; the same letters with two plain lines, a solid wedge "
            "toward the reader and a hashed wedge away from the reader; balls and sticks; and balls so large that they "
            "cut into each other.")
def four_ways(a, b, c, d):
    molecules.lewis(a, METHANE, bond=0.95)
    a.caption = "who holds whom"

    b.fixed = 1.0
    ends = {"plain up": (-0.0, 1.0), "plain left": (-0.95, -0.33), "wedge": (0.62, -0.72), "hash": (0.98, -0.08)}
    for kind, p in ends.items():
        p = np.array(p)
        u = p / np.linalg.norm(p)
        n, s, e = np.array([-u[1], u[0]]), 0.22 * u, p - 0.2 * u
        if kind == "wedge":
            b.path([s, e + 0.085 * n, e - 0.085 * n], closed=True, fill="ink", color=None)
        elif kind == "hash":
            for t in np.linspace(0.1, 1, 7):
                q = s + t * (e - s)
                b.segment(q - 0.085 * t * n, q + 0.085 * t * n, width=0.9)
        else:
            b.segment(s, e, width=0.9)
        b.label(p, r"\mathrm{H}", pos="center")
    b.label((0, 0), r"\mathrm{C}", pos="center")
    b.caption = "which way"

    models.molecule(c, METHANE, turn=20, tilt=10, scale=0.95)
    c.caption = "angles and lengths"

    d.fixed = 1.0
    full = models.mo.solid(METHANE)
    balls = []
    for atom, p in zip(full[0].atoms, np.array(full[1]), strict=True):
        x, y, z = models.view(p, 20, 10)
        balls.append((z, x, y, atom.symbol))
    k = 0.62
    for x, y, r, symbol in slices(balls):
        d.circle((k * x, k * y), k * r, n=60, fill=elements.colour(symbol) if symbol != "C" else tint("#43474D", 0.1), color=None)
    for x, y in edges(balls):
        d.path([(k * p, k * q) for p, q in zip(x, y, strict=True)], color="ink", width=0.7)
    d.caption = "how much room"


def slices(balls, n=60):
    """Each ball as discs from back to front, all in one order of depth, so that the balls cut into each other."""
    out = []
    for z, x, y, symbol in balls:
        big = RADIUS[symbol]
        for h in np.linspace(0, big, n, endpoint=False):
            out.append((z + h, x, y, float(np.sqrt(big ** 2 - h ** 2)), symbol))
    return [(x, y, r, symbol) for _, x, y, r, symbol in sorted(out)]


def edges(balls):
    """The outline of each ball where no other ball is in front of it, and the lines where two balls meet."""
    runs = []
    t = np.linspace(0, 2 * np.pi, 361)

    def seen(x, y, z, skip):
        for j, (zj, xj, yj, sj) in enumerate(balls):
            if j in skip:
                continue
            h = RADIUS[sj] ** 2 - (x - xj) ** 2 - (y - yj) ** 2
            if h > 0 and zj + np.sqrt(h) > z + 1e-6:
                return False
        return True

    def cut(pts, skip):
        run = []
        for x, y, z in pts:
            if seen(x, y, z, skip):
                run.append((x, y))
            else:
                if len(run) > 1:
                    runs.append(tuple(zip(*run, strict=True)))
                run = []
        if len(run) > 1:
            runs.append(tuple(zip(*run, strict=True)))

    for i, (z, x, y, s) in enumerate(balls):
        cut([(x + RADIUS[s] * np.cos(a), y + RADIUS[s] * np.sin(a), z) for a in t], {i})
    for i, (zi, xi, yi, si) in enumerate(balls):
        for j, (zj, xj, yj, sj) in enumerate(balls[:i]):
            p, q = np.array([xi, yi, zi]), np.array([xj, yj, zj])
            w = q - p
            far = np.linalg.norm(w)
            along = (far ** 2 + RADIUS[si] ** 2 - RADIUS[sj] ** 2) / (2 * far)
            if along ** 2 >= RADIUS[si] ** 2 or far >= RADIUS[si] + RADIUS[sj]:
                continue
            w /= far
            u = np.cross(w, [0.3, 0.8, 0.52])
            u /= np.linalg.norm(u)
            v, r = np.cross(w, u), np.sqrt(RADIUS[si] ** 2 - along ** 2)
            ring = [p + along * w + r * (np.cos(a) * u + np.sin(a) * v) for a in t]
            # the ring is on the front of both balls where the reader sees it
            cut([tuple(g) if (g - p)[2] > 0 and (g - q)[2] > 0 else (0, 0, -99) for g in ring], {i, j})
    return runs
