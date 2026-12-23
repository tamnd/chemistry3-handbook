"""Q1, Chapter 12, fig:huc-squares-of-numbers. Butadiene: two filled functions, their squares and products, and the sums."""

from _q1_12 import BACK, FULL, GAIN, KINETIC, SQUARE, STRUT, bar, chain, cloud, lobes, np, page, put, sticks, zigzag

from chb.figlib import figure

ORDERS = (0.894, 0.447, 0.894)


@figure("q1-12-squares-of-numbers", size=(FULL, 3.3), kind="graph",
        alt="Three columns: the first function of butadiene, the second function, and their sum. Under the first function the violet bars at the four atoms are 0.28, "
            "0.72, 0.72, 0.28 and the green bars at the bonds 0.45, 0.72, 0.45. Under the second they are 0.72, 0.28, 0.28, 0.72 and 0.45, minus 0.28, 0.45. The "
            "sums are 1 at each atom, and 0.89, 0.45, 0.89 at the bonds.")
def squares_and_products(c):
    page(c, FULL, 3.3)
    _, f, occ, _, q, p = cloud(4, chain(4), 4)
    assert np.allclose(q, 1) and np.allclose(list(p.values()), ORDERS, atol=0.0006)
    f = f[:, :2] * np.sign(f[0, :2])
    assert np.allclose(np.abs(f[:, 0]), (0.372, 0.602, 0.602, 0.372), atol=0.0006)
    step, unit = 0.92, 1.45
    for k, name in enumerate(("first function", "second function", "both together")):
        x0 = 1.0 + 4.4 * k
        xs = [x0 + step * i for i in range(4)]
        sq = 2 * f[:, k] ** 2 if k < 2 else q
        pr = 2 * f[:-1, k] * f[1:, k] if k < 2 else np.array(list(p.values()))
        at = (x0 + 1.5 * step, 6.85)
        pts = put(zigzag(4), at, step / 0.866)
        if k < 2:
            sticks(c, pts, chain(4), width=1.3, layer=BACK, color="muted")
            lobes(c, pts, f[:, k], scale=0.62)
        else:
            for (i, j), v in p.items():
                c.segment(pts[i], pts[j], color="ink", width=6 * v)
        c.text((at[0], 7.85), STRUT + name)
        for y, vals, shift in ((3.95, sq, 0), (1.6, pr, step / 2)):
            c.segment((x0 - 0.45, y), (x0 + 3 * step + 0.45, y), color="ink", width=0.9)
            for i, v in enumerate(vals):
                x = xs[i] + shift
                colour = SQUARE if shift == 0 else GAIN if v > 0 else KINETIC
                bar(c, x - 0.2, y, x + 0.2, y + unit * v, colour, k=0.6)
                c.label((x, y + unit * v), f"{v:.2f}".replace("-", "{-}").replace("1.00", "1"), pos="above" if v > 0 else "below", gap=2, size="footnotesize", tick=True)
        if k:
            c.label((x0 - 0.82, 4.6), "+" if k == 1 else "=", pos="center", size="large")
            c.label((x0 - 0.82, 2.2), "+" if k == 1 else "=", pos="center", size="large")
        c.text((at[0], 3.6), STRUT + "at the atoms", size="footnotesize", color=SQUARE)
        c.text((at[0], 0.4), STRUT + "at the bonds", size="footnotesize", color=GAIN)
