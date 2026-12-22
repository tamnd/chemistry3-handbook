"""P1, Chapter 10, fig:lew-not-a-shape. One Lewis structure of water, drawn in three ways, and one that differs."""

from _p1_10 import BAD, MARK, Dots, draw

from chb.figlib import FULL, figure

FORMS = [[("O", 0, 0), ("H", -1, 0), ("H", 1, 0)], [("O", 0, 0), ("H", -.79, -.61), ("H", .79, -.61)], [("O", 0, 0), ("H", 0, 1), ("H", 1, 0)]]
OTHER = Dots([("O", 0, 0), ("H", 1, 0), ("H", 2, 0)], {(0, 1): 1, (1, 2): 1}, [4, 0, 0])


@figure("p1-10-not-a-shape", size=(FULL, 1.65), kind="structure",
        alt="Water drawn in a straight line, bent, and with a right angle: each time O has two lines and two lone pairs, so "
            "the three are one Lewis structure. A fourth drawing has O, H, H in a row, with two lines at the middle H: it is "
            "another structure, where O counts six and the middle H four.")
def not_a_shape(c):
    c.fixed = 1.0
    for x, atoms in zip((1.0, 4.0, 6.7), FORMS, strict=True):
        d = Dots(atoms, {(0, 1): 1, (0, 2): 1}, [4, 0, 0])
        assert d.full and d.electrons == 8
        draw(c, d, (x, 0.3))
    assert OTHER.electrons == 8 and OTHER.around(1) == 4 and OTHER.around(0) == 6 and not OTHER.full
    draw(c, OTHER, (9.9, 0.3), signs=False, bad=(1,))
    c.text((4.0, -1.25), "one and the same structure", pos="center", color=MARK)
    c.text((10.85, -1.25), "wrong: O counts 6, this H counts 4", pos="center", color=BAD)
