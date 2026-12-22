"""F1, Chapter 9, fig:eig-co2-table. The four numbers of the matrix of the two bonds, and what each of them comes from."""

from _f1_09 import CO2, KEEP, M_C, M_O, OTHER, STIFF, co2, matrix

from chb.figlib import FULL, figure

COLOURS = "real"
assert abs(CO2[0, 1] / (STIFF / M_C) + 1) < 1e-12 and abs(CO2[0, 0] / (STIFF / M_O + STIFF / M_C) - 1) < 1e-12


@figure("f1-09-co2-table", size=(FULL, 2.6), kind="drawing",
        alt="Left: a molecule O C O with its two bonds marked 1 and 2, and a frame around the carbon atom that both bonds share. Right: the "
            "matrix with k over m of O plus k over m of C on the diagonal, and minus k over m of C beside the diagonal. The diagonal is "
            "marked as a bond pulled by itself, and the number beside it as the pull that comes through the carbon.")
def co2_table(c):
    px = co2(c, 2.1, 1.5, (0, 0, 0), gap=1.6, scale=1.1)
    c.circle((px[1], 1.5), 0.62, color=OTHER, width=1.2, dash="dashed")
    c.text(((px[0] + px[1]) / 2 - 0.05, 1.95), "bond 1", pos="above", gap=0)
    c.text(((px[1] + px[2]) / 2 + 0.05, 1.95), "bond 2", pos="above", gap=0)
    c.text((px[1], 0.72), "shared", pos="below", gap=0, color=OTHER)
    d, o = r"$\dfrac{k}{m_\mathrm{O}} + \dfrac{k}{m_\mathrm{C}}$", r"$-\dfrac{k}{m_\mathrm{C}}$"
    x, dx, dy = 8.6, 2.7, 1.35
    matrix(c, (x, 1.5), [["", ""], ["", ""]], ("ink", "ink"), dx=dx, dy=dy)
    for i in range(2):
        for j in range(2):
            c.text((x + (j - 0.5) * dx, 1.5 - (i - 0.5) * dy), d if i == j else o, pos="center", gap=0, color=KEEP if i == j else OTHER)
    c.text((x - 0.5 * dx, 3.25), "bond 1 alone", pos="center", gap=0, color=KEEP)
    c.text((x + 0.5 * dx, 3.25), "what bond 2 does", pos="center", gap=0, color=OTHER)
    c.text((x - 0.5 * dx, -0.3), "what bond 1 does", pos="center", gap=0, color=OTHER)
    c.text((x + 0.5 * dx, -0.3), "bond 2 alone", pos="center", gap=0, color=KEEP)
    c.text((x + dx + 0.35, 1.5 + 0.5 * dy), "on bond 1", pos="right", gap=0)
    c.text((x + dx + 0.35, 1.5 - 0.5 * dy), "on bond 2", pos="right", gap=0)
    c.view(-0.1, 13.4, -0.6, 3.6)
