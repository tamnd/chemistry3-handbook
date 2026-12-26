"""O3, Chapter 2: all four on one side."""

from _o3_02_draw import FULL, page, bond_letters, IN, math, np, OUT, SMALL_RING, tint, words, figure


@figure("o3-02-all-four-on-one-side", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Left, a carbon atom of methane with a dashed line for a sheet of paper through it: two of its hydrogen atoms are "
            "drawn on one side of the line and two on the other. Right, an inside atom of the propellane with the same dashed "
            "line: its three bridges and the other inside atom all lie on the right side of it.")
def all_four_on_one_side(c):
    page(c, FULL, 2.5)
    o = np.array([3.0, 3.0])
    c.segment((3.0, 1.1), (3.0, 5.0), color=IN, width=1.2, dash="dashed")
    for a in (54.75, -54.75, 125.25, 234.75):
        e = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.segment(o, o + 1.05 * e, color="ink", width=1.6)
        words(c, *(o + 1.32 * e), "H")
    bond_letters(c, o, "C", 0.22)
    words(c, 3.0, 0.45, "methane")
    words(c, 3.1, 5.35, "a sheet of paper, from its edge", IN)
    o, q = np.array([9.0, 3.0]), np.array([11.4, 3.0])
    c.segment((9.0, 1.1), (9.0, 5.0), color=IN, width=1.2, dash="dashed")
    c.segment(o, q, color="#BE123C", width=1.4, dash="dashed")
    for h in (1.905, -1.905, 0.75):
        m = (o + q) / 2 + (0, h)
        for a in (o, q):
            c.segment(a, m, color="ink", width=1.6 if abs(h) > 1 else 1.0)
        bond_letters(c, m, "C", 0.2)
    for a in (o, q):
        c.circle(a, 0.26, fill=tint(SMALL_RING, 0.7), color=SMALL_RING, width=1.0)
        words(c, *a, "C", SMALL_RING)
    c.arc(o, 0.75, 0, 57.8, color=OUT, width=1.0)
    words(c, 8.7, 4.35, "58° between a", OUT, pos="left")
    words(c, 8.7, 3.93, "bridge and the axis", OUT, pos="left")
    c.segment((8.72, 4.2), (9.42, 3.65), color=OUT, width=0.6)
    words(c, 8.55, 2.75, "nothing here", "mutedtext", pos="left")
    words(c, 10.2, 0.45, "[1.1.1]propellane")
