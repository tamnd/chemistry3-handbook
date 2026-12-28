"""Q2, Chapter 9, fig:spr-left. The computed curve, the part of the other terms, and what is left."""

from _q2_09 import BY_XTB, FIELD, FULL, GREY, PARTS, SMALL, TERMS, TURN, XTB, computed, graph, page, words

from chb.figlib import figure


@figure("q2-09-what-is-left-for-the-twist", size=(FULL, 2.9), kind="graph",
        alt="Three curves of butane against the angle of twist from 0 to 180 degrees. The whole curve of GFN2-xTB starts at 20.7 and has "
            "a hill of 10.7 at 120. The part of the springs and the far pairs starts at 14.9, falls to 3 at 75, and has a low hill of 4.5 at "
            "about 115. The difference is what the twist term must give: 5.8 at 0, minus 0.9 at 60 and 6.2 at 120.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.2, 1.35, 9.6, 6.5), (0, 180), (-2, 22), range(0, 181, 30), (0, 5, 10, 15, 20), "angle of twist / degree", "energy above the anti shape / (kJ/mol)", xat=-2)
    c.segment(f(0, 0), f(180, 0), color=GREY, width=0.6)
    others = [sum(PARTS[k][i] for k in TERMS if k != "twist") for i in range(len(TURN))]
    left = [a - b for a, b in zip(BY_XTB, others)]
    print("others", [round(v, 1) for v in others], "left", [round(v, 1) for v in left])
    c.path([f(a, v) for a, v in zip(TURN, BY_XTB)], color=XTB, width=1.4, smooth=True)
    computed(c, [f(a, v) for a, v in zip(TURN, BY_XTB)], color=XTB)
    c.path([f(a, v) for a, v in zip(TURN, others)], color=GREY, width=1.4, dash="dashed", smooth=True)
    computed(c, [f(a, v) for a, v in zip(TURN, others)], color=GREY, square=True, r=0.075)
    c.path([f(a, v) for a, v in zip(TURN, left)], color=FIELD, width=2.0, smooth=True)
    words(c, 9.75, 5.6, "the whole curve", pos="right", color=XTB)
    words(c, 9.75, 5.15, "(GFN2-xTB)", pos="right", color=XTB, size=SMALL)
    words(c, 9.75, 4.2, "springs and far pairs", pos="right", color=GREY)
    words(c, 9.75, 3.75, "(MMFF94)", pos="right", color=GREY, size=SMALL)
    words(c, 9.75, 2.8, "left for the twist", pos="right", color=FIELD)
