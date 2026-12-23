"""S14, Chapter 8, fig:met-density-from-the-cell. The density of copper for 1, 2, 4 and 5 atoms in the cube, and the weighed values."""

from _s14_08 import COPPER, EDGE, METALLIC, STRUT, ball, page

from chb.figlib import FULL, figure

MASS, U, CUBE, WEIGHED = 63.55, 1.6605e-24, 361.5e-10, (8.83, 8.94)   # u, g, cm, g/cm3


def x(rho):
    return 0.7 + 12.0 * rho / 12.5


@figure("s14-08-density-from-the-cell", size=(FULL, 1.95), kind="graph",
        alt="A line for the density from 0 to 12 g for a cubic centimetre. One atom in the cube gives 2.23, two give 4.47, four give 8.93 and five give 11.2. The weighed pieces "
            "lie in a narrow band from 8.83 to 8.94, and the mark for four atoms lies in it.")
def density_from_the_cell(c):
    page(c, FULL, 1.95)
    y = 1.55
    c.polygon([(x(WEIGHED[0]), y - 0.32), (x(WEIGHED[1]), y - 0.32), (x(WEIGHED[1]), y + 1.35), (x(WEIGHED[0]), y + 1.35)], fill=METALLIC, color=METALLIC, width=0.6)
    c.arrow((x(0), y), (13.2, y), color="ink", width=1.0)
    for t in range(0, 13, 2):
        c.tick((x(t), y), (0, 1))
        c.label((x(t), y), str(t), pos="below", gap=4, tick=True)
    for n in (1, 2, 4, 5):
        rho = n * MASS * U / CUBE ** 3
        for k in range(n):
            ball(c, (x(rho) + 0.36 * (k - (n - 1) / 2), y + 1.95), 0.17, COPPER)
        c.label((x(rho), y + 0.95), f"{rho:.2f}" if rho < 10 else f"{rho:.1f}", pos="center" if n != 4 else "right", color=EDGE[COPPER], gap=4)
        if n != 4:
            c.arrow((x(rho), y + 0.65), (x(rho), y + 0.05), color=EDGE[COPPER], width=1.2)
    c.text((x(8.885), y + 2.55), STRUT + "weighed: 8.83 to 8.94", color=METALLIC)
    c.text((6.7, 0.38), STRUT + "density, in g for one cm³")
    c.text((x(0) - 0.4, y + 2.55), STRUT + "atoms in the cube", pos="right", gap=0)
