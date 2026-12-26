"""O3, Chapter 4, fig:sup-water-oxygen. Methoxide with three water molecules, and the same ion without them."""

from _o3_04 import GREY, SHELL, charge, cluster, methoxide, np, page, water_to_minus, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o3-04-water-holds-oxygen", size=(FULL, H), kind="molecule-3d",
        alt="On the left methoxide with three water molecules. A dashed line leads from one hydrogen atom of each to the oxygen atom with the minus. On the right the same "
            "ion alone.")
def held(c):
    page(c, FULL, H)
    turn, tilt, s = 84, 24, 0.92
    bodies = [methoxide()] + [water_to_minus((0, 0, 0), u, 1.7, spin=60 + 70 * k) for k, u in enumerate(SHELL)]
    spot = cluster(c, bodies, (4.1, 3.5), s, turn, tilt, bonds=[(0.36 * np.array(u), 1.45 * np.array(u)) for u in SHELL])
    p = spot((0, 0, 0))
    charge(c, p[0] + 0.12, p[1] + 0.55)
    words(c, 4.1, 0.3, "in water: three hydrogen bonds")
    c.segment((8.3, 0.7), (8.3, 6.9), color=GREY, width=0.7, dash="dashed")
    spot = cluster(c, [methoxide()], (10.9, 3.5), s, turn, tilt)
    p = spot((0, 0, 0))
    charge(c, p[0] + 0.12, p[1] + 0.55)
    words(c, 10.9, 0.3, "in a liquid without OH: none")
