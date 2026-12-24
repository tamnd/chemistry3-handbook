"""O2, Chapter 9, fig:bnz-problem-judge. Three drawings of the levels of the ring of five with a minus charge. Only C is right."""

from _o2_09 import CENTRE, compass, ladder, page, polygon_levels, tag

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-09-problem-three-circles", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three circles with a pentagon and the levels beside them. A: the pentagon stands on a side, two levels at the bottom, two in the middle and one at the top, and the four lowest are "
            "filled in order. B: one corner down, one level at the bottom with two electrons, one of the two middle levels full and the other one empty, one upper level full. C: one corner down, "
            "and the three lowest levels are full.")
def three(c):
    page(c, FULL, H)
    y, r, u = 1.85, 1.25, 0.625
    good = polygon_levels(5)
    turned = sorted((-v for v in good), reverse=True)
    for k, (letter, lv, occ, t) in enumerate((("A", turned, (2, 2, 2, 0, 0), 36), ("B", good, (2, 2, 0, 2, 0), 0), ("C", good, (2, 2, 2, 0, 0), 0))):
        x = 0.1 + 4.5 * k
        tag(c, x + 0.25, 4.05, letter)
        compass(c, x + 1.35, y, r, 5, CENTRE, t)
        c.path([(x + 0.05, y), (x + 4.2, y)], color="muted", width=0.8, dash="dotted")
        ladder(c, x + 3.42, y, lv, occ, u, 0.64, 0.14, high=0.42)
