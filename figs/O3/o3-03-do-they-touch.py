"""O3, Chapter 3: do they touch."""

from _o3_03 import RADIUS
from _o3_03_draw import FULL, page, BACK, EMPTY_INK, ethane, FULL_INK, math, np, tint, words, figure


@figure("o3-03-do-they-touch", size=(FULL, 2.7), aspect="auto", kind="molecule-3d",
        alt="Ethane in two forms, seen so that the nearest pair of hydrogen atoms of different ends lies in front. Each "
            "hydrogen atom is a ball with a radius of 1.20 angstroms. In the gap form the pair is 2.53 angstroms apart, and "
            "the two balls have a small gap between them. On top it is 2.32, and the balls cut a little into each other.")
def do_they_touch(c):
    page(c, FULL, 2.7)
    scale = 0.92
    for x, turn, name, small in ((3.4, 60, "gap form", 2.53), (10.1, 0, "on top", 2.32)):
        atoms, bonds = ethane(turn)
        m = math.radians(turn / 2)
        spots = [np.array([x + scale * a[1], 3.75 + scale * (a[3] * math.cos(m) - a[2] * math.sin(m))]) for a in atoms]
        depth = [a[2] * math.cos(m) + a[3] * math.sin(m) for a in atoms]
        pair = (2, 5)
        for i in sorted(range(len(atoms)), key=lambda q: depth[q]):
            if atoms[i][0] == "H":
                ink = FULL_INK if atoms[i][1] > 0 else EMPTY_INK
                c.circle(spots[i], scale * RADIUS, fill=tint(ink, 0.72 if i in pair else 0.9), color=ink, width=1.2 if i in pair else 0.5, layer=1 if i in pair else BACK)
        for i, j in bonds:
            if 2 in (i, j) or 5 in (i, j) or (i, j) == (0, 1):
                c.segment(spots[i], spots[j], color="ink", width=1.3)
        for i in (0, 1):
            c.circle(spots[i], 0.1, fill="ink", color="ink")
            words(c, spots[i][0] + (0.24 if i == 0 else -0.24), spots[i][1] + 0.2, "C")
        c.segment(spots[2], spots[5], color="#BE123C", width=1.4, dash="dashed")
        for i in pair:
            c.circle(spots[i], 0.06, fill="#BE123C", color="#BE123C")
            words(c, spots[i][0] + (0.3 if atoms[i][1] > 0 else -0.3), spots[i][1] + (0.35 if turn and i == 5 else -0.35), "H")
        words(c, x, 0.85, f"{name}: {small:.2f} Å")
    words(c, 6.75, 0.3, "radius of a ball 1.20 Å; two of them touch at 2.40 Å", "mutedtext")
