"""O3, Chapter 3: do they touch."""

from _o3_03 import RADIUS
from _o3_03_draw import FULL, page, bond_letters, EMPTY_INK, ethane, FULL_INK, np, words, figure


@figure("o3-03-do-they-touch", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="Ethane from the side in two forms, with large pale balls of the radius 1.20 angstroms on the hydrogen atoms. In "
            "the gap form the shortest distance between two hydrogen atoms of different ends is 2.53 angstroms, and the balls "
            "do not touch. On top it is 2.32, and they cut a little into each other.")
def do_they_touch(c):
    page(c, FULL, 2.9)
    scale = 0.98
    for x, turn, name, small in ((3.4, 60, "gap form", 2.53), (10.1, 0, "on top", 2.32)):
        atoms, bonds = ethane(turn)
        spots = {}
        for i, a in enumerate(atoms):
            spots[i] = np.array([x + scale * a[1], 3.95 + scale * a[2]])
        for i, a in sorted(enumerate(atoms), key=lambda q: q[1][3]):
            if a[0] == "H":
                c.circle(spots[i], scale * RADIUS, fill=None, color=FULL_INK if a[1] > 0 else EMPTY_INK, width=0.9, dash="solid" if a[3] >= -0.2 else "dashed")
        for i, j in bonds:
            c.segment(spots[i], spots[j], color="ink", width=1.5)
        for i, p in spots.items():
            bond_letters(c, p, atoms[i][0], 0.2)
        words(c, x, 0.8, name + ": " + f"{small:.2f} Å")
    words(c, 6.75, 0.3, "the circles have a radius of 1.20 Å; two of them touch at 2.40 Å", "mutedtext")
