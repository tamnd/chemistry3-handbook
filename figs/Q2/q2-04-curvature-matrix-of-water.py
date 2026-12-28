"""Q2, Chapter 4, fig:min-matrix. The 81 curvatures of water at its best shape as coloured squares."""
from _q2_04 import FULL, STRUT, figure, lines, np, num, page, rows, tint


@figure("q2-04-curvature-matrix-of-water", size=(FULL, 3.1), kind="drawing",
        alt="Nine rows and nine columns of squares for the coordinates x, y and z of the atoms O, H1 and H2. Dark blue squares lie on the diagonal for x and y of the oxygen atom for x of H1 and for y of H2. Red squares join the oxygen atom to H1 and H2. The rows and columns for z are white.")
def drawing(c):
    page(c, FULL, 3.1)
    b = np.zeros((9, 9))
    for r in rows("Q2", "walks", "extract", "bends.csv"):
        if r["shape"] == "water-bent":
            b[int(r["row"]) - 1, int(r["column"]) - 1] = float(r["value_Eh_per_bohr2"])
    assert np.abs(b - b.T).max() < 2e-5 and round(b[0, 0], 2) == 0.66 and round(b[3, 3], 2) == 0.61 and round(b[0, 3], 2) == -0.60
    assert np.abs(b[2::3]).max() < 0.005
    s, x0, y1 = 0.68, 2.6, 6.95
    for i in range(9):
        for j in range(9):
            v = b[i, j] / 0.67
            color = tint("#1D4ED8" if v > 0 else "#BE123C", 1 - min(1, abs(v)) ** 0.7)
            c.polygon([(x0 + s * (j + p), y1 - s * (i + q)) for p, q in ((0, 0), (1, 0), (1, 1), (0, 1))], color="light", fill=color, width=0.4)
    for k in (0, 3, 6, 9):
        c.segment((x0, y1 - s * k), (x0 + 9 * s, y1 - s * k), color="ink", width=1.1)
        c.segment((x0 + s * k, y1), (x0 + s * k, y1 - 9 * s), color="ink", width=1.1)
    for k in range(9):
        c.text((x0 - 0.25, y1 - s * (k + 0.5)), f"${'xyz'[k % 3]}$", gap=0, color="muted")
        c.text((x0 + s * (k + 0.5), y1 + 0.25), f"${'xyz'[k % 3]}$", gap=0, color="muted")
    for k, name in enumerate(("O", "H1", "H2")):
        c.text((x0 - 0.75, y1 - s * (3 * k + 1.5)), STRUT + name, gap=0)
        c.text((x0 + s * (3 * k + 1.5), y1 + 0.65), STRUT + name, gap=0)
    # the key
    for k in range(61):
        v = 0.6 * (1 - k / 30)
        color = tint("#1D4ED8" if v > 0 else "#BE123C", 1 - min(1, abs(v) / 0.67) ** 0.7)
        y = 6.2 - 0.07 * k
        c.polygon([(10.1, y), (10.6, y), (10.6, y - 0.07), (10.1, y - 0.07)], color=None, fill=color)
    for v in (0.6, 0.3, 0, -0.3, -0.6):
        c.text((10.75, 6.2 - 0.07 * 30 * (1 - v / 0.6) - 0.03), STRUT + num(v, 1), pos="right", gap=0, size="footnotesize")
    lines(c, 11.2, 1.35, "curvature,", "$E_\\mathrm{h}/\\mathrm{bohr}^2$", color="muted")
