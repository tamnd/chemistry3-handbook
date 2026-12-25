"""P6, Chapter 8, fig:qui-three-blocks. One mole of atoms of lead, copper and diamond, drawn to one scale."""

from _p6_08 import DIAMOND, FULL, GREY, HEAT, MANY, MASS, ROOM, SMALL, STORE, page, rect, tint, words

from chb.figlib import figure

CELL = 3.56679e-8  # cm, the edge of the cell of diamond with 8 atoms, wyckoff1963
BLOCKS = (
    ("lead", "Pb", MASS["Pb"] / 11.35, "207.2 g", "18.3 cm³", STORE),
    ("copper", "Cu", MASS["Cu"] / 8.96, "63.55 g", "7.09 cm³", MANY),
    ("diamond", "C", 6.02214076e23 * CELL**3 / 8, "12.01 g", "3.42 cm³", GREY),
)


@figure("p6-08-three-blocks-one-mole", size=(FULL, 2.85), kind="drawing",
        alt="Three cubes on a table. The one of lead has 18.3 cubic centimetres and 207.2 grams, the one of copper 7.09 and 63.55, the one of"
        " diamond 3.42 and 12.01. For one degree they take 26.8, 24.4 and 6.1 joules.")
def f(c):
    page(c, FULL, 2.85)
    heat = {"Pb": HEAT["Pb"][ROOM], "Cu": HEAT["Cu"][ROOM], "C": DIAMOND}
    c.segment((0.5, 2.75), (12.9, 2.75), color=GREY, width=1.2)
    for x, (name, s, volume, grams, cubic, color) in zip((2.4, 6.9, 11.0), BLOCKS):
        a = volume ** (1 / 3)
        assert f"{volume:.3g} cm³" == cubic, volume
        d, x0, y0 = 0.32 * a, x - 0.58 * a, 2.75
        rect(c, x0, y0, x0 + a, y0 + a, fill=color, k=0.6, width=1.0)
        c.path([(x0, y0 + a), (x0 + d, y0 + a + d), (x0 + a + d, y0 + a + d), (x0 + a, y0 + a)], closed=True, width=1.0, fill=tint(color, 0.8))
        c.path([(x0 + a, y0), (x0 + a + d, y0 + d), (x0 + a + d, y0 + a + d), (x0 + a, y0 + a)], closed=True, width=1.0, fill=tint(color, 0.4))
        words(c, x, 2.35, name)
        words(c, x, 1.85, f"{grams}, {cubic}", size=SMALL)
        rect(c, x - 1.45, 0.3, x + 1.45, 1.2, color=color, fill=color, k=0.9)
        words(c, x, 0.75, f"{heat[s]:.1f} J for 1 K")
    assert [f"{heat[s]:.1f}" for s in ("Pb", "Cu", "C")] == ["26.8", "24.4", "6.1"]
