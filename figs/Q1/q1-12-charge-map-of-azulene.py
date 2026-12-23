"""Q1, Chapter 12, fig:huc-charge-map-of-azulene. The electrons of the cloud at each atom of naphthalene and of azulene."""

from _q1_12 import AZUL, AZUL_XY, FILL, FULL, KINETIC, NAPH, NAPH_XY, SQUARE, atoms, cloud, lines, math, np, page, put, sticks, tint

from chb.figlib import figure

CHARGES = (1.173, 1.047, 1.173, 1.027, 1.027, 0.855, 0.986, 0.870, 0.986, 0.855)


@figure("q1-12-charge-map-of-azulene", size=(FULL, 2.75), kind="structure",
        alt="Left, the frame of naphthalene with the number 1 beside each of its ten atoms and no discs. Right, azulene. Violet discs in the ring of five: 1.17 twice and 1.05, "
            "and 1.03 at the two atoms in the middle. Red discs in the ring of seven: 0.85 twice, 0.99 twice and 0.87.")
def charges(c):
    page(c, FULL, 2.75)
    for bonds, xy, at, s, name in ((NAPH, NAPH_XY, (3.05, 3.85), 1.2, "naphthalene"), (AZUL, AZUL_XY, (9.75, 3.85), 1.35, "azulene")):
        q = cloud(10, bonds, 10)[4]
        assert np.allclose(q, 1 if bonds is NAPH else CHARGES, atol=0.0006)
        mid = np.mean(xy, axis=0)
        pts = put([(x - mid[0], y - mid[1]) for x, y in xy], at, s)
        sticks(c, pts, bonds, width=1.5)
        for i, (p, v) in enumerate(zip(pts, q, strict=True)):
            if abs(v - 1) > 1e-6:
                colour = SQUARE if v > 1 else KINETIC
                c.circle(p, 1.25 * math.sqrt(abs(v - 1)), color=colour, width=0.9, fill=tint(colour, 0.6), layer=FILL)
            near = [np.array(pts[b if a == i else a]) for a, b in bonds if i in (a, b)]
            out = np.array(p) - np.mean(near, axis=0)
            if len(near) == 3:
                out = np.array([0.35 if bonds is AZUL else 0.0, np.sign(p[1] - at[1])]) if bonds is NAPH else np.array([0.0, np.sign(p[1] - at[1])])
            out = out / np.linalg.norm(out)
            r = 0.3 + 1.25 * math.sqrt(abs(v - 1))
            c.label(tuple(np.array(p) + (r + 0.12 * abs(out[0])) * out), "1" if abs(v - 1) < 1e-6 else f"{v:.2f}", pos="center", size="footnotesize", tick=True)
        atoms(c, pts, 0.07)
        lines(c, at[0], 0.95, name)
    c.text((8.0, 0.4), "too few", color=KINETIC)
    c.text((11.6, 0.4), "too many", color=SQUARE)
