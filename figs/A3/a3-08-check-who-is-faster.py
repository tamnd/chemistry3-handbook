"""A3, Chapter 8, fig:ppr-check-faster. Two diaries with the shares 0.7 and 0.3."""

from _a3_08 import FIRST, SECOND, WATER, diary, model, page, plot, spot, words

from chb.figlib import FULL, figure

H = 3.3


@figure("a3-08-check-who-is-faster", size=(FULL, H), kind="graph",
        alt="Way against time, both as parts of the whole. A dashed line for the water rises to 1. Molecule 1 climbs in steps to 0.7 and molecule 2 to 0.3. All "
            "rising pieces are parallel to the dashed line.")
def faster(c):
    page(c, FULL, H)
    f = plot(c, (1.5, 1.35, 12.2, 7.3), (0, 1), (0, 1), [k / 10 for k in range(0, 11, 2)], [k / 10 for k in range(0, 11)], "part of the time of the run", "part of the way of the front")
    c.segment(spot(f, 0, 0), spot(f, 1, 1), color=WATER, width=1.4, dash="dashed")
    for p, n, seed, ink, dash in ((0.7, 6, 8, SECOND, "solid"), (0.3, 7, 8, FIRST, "solid")):
        way = diary(p, n, 1, 1, seed)
        c.path([spot(f, *q) for q in way], color=ink, width=2.0, dash=dash)
    p = spot(f, 0.99, 0.55)
    words(c, p[0], p[1], "molecule 1", SECOND, "left")
    p = spot(f, 0.99, 0.15)
    words(c, p[0], p[1], "molecule 2", FIRST, "left")
    p = spot(f, 0.55, 0.68)
    words(c, p[0], p[1], "the water", WATER, "left")
    model(c, 12.2, 7.85)
