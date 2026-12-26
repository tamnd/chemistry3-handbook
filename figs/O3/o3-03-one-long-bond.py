"""O3, Chapter 3: one long bond."""

from _o3_03_draw import FULL, page, bond_letters, drop, EMPTY_INK, FULL_INK, GREY, math, np, words, figure


@figure("o3-03-one-long-bond", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Methylamine from the side. At the nitrogen atom on the right the lone pair, a blue cloud, points down. The C-H "
            "bond at the left carbon atom that points up, on the opposite side, is orange: 110.0 picometres, at 115 degrees "
            "to the C-N bond. The two other C-H bonds have 109.3 picometres and 109 degrees.")
def one_long_bond(c):
    page(c, FULL, 2.6)
    p, q = np.array([5.1, 3.3]), np.array([7.9, 3.3])
    a = math.radians(115)
    h = p + 1.95 * np.array([math.cos(a), math.sin(a)])
    drop(c, q, 157, 1.75, 0.5, FULL_INK)
    words(c, 9.25, 1.75, "lone pair: lends", FULL_INK, pos="right")
    c.segment(p, q, color="ink", width=1.8)
    c.segment(p, h, color=EMPTY_INK, width=2.6)
    bond_letters(c, h + 0.06 * (h - p), "H", 0.24, EMPTY_INK)
    for g, dash in (((3.75, 2.55), "wedge"), ((4.55, 1.65), "dash")):
        g, d = np.array(g), None
        c.segment(p, g, color="ink", width=2.4 if dash == "wedge" else 1.3, dash="solid" if dash == "wedge" else "dashed")
        bond_letters(c, g, "H", 0.22)
    for g, dash in (((9.05, 4.35), "wedge"), ((8.25, 4.95), "dash")):
        c.segment(q, g, color="ink", width=2.4 if dash == "wedge" else 1.3, dash="solid" if dash == "wedge" else "dashed")
        bond_letters(c, g, "H", 0.22)
    bond_letters(c, p, "C", 0.24)
    bond_letters(c, q, "N", 0.24)
    t = np.linspace(0, a, 20)
    c.path([p + 0.75 * np.array([math.cos(v), math.sin(v)]) for v in t], color=GREY, width=0.8)
    words(c, 5.45, 4.35, "115°", pos="right")
    words(c, 3.95, 5.1, "110.0 pm: borrows", EMPTY_INK, pos="left")
    words(c, 3.35, 2.1, "the two others:", pos="left")
    words(c, 3.35, 1.65, "109.3 pm, 109°", pos="left")
    words(c, 6.8, 0.35, "thick lines point to you, dashed ones away from you", "mutedtext")
