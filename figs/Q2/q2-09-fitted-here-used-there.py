"""Q2, Chapter 9, fig:spr-outside. Three cosines fitted to half of the curve of butane."""

from _q2_09 import BACK, BY_XTB, FIELD, FULL, TURN, XTB, arrow, computed, fit_twist, graph, page, through, tint, twist, words

from chb.figlib import figure


@figure("q2-09-fitted-here-used-there", size=(FULL, 2.9), kind="graph",
        alt="Energy of butane against the angle of twist. A coloured field covers 90 to 180 degrees, where seven rings of GFN2-xTB lie on the fitted curve. "
            "To the left of the field the fitted curve leaves the rings: at 60 degrees it is 0.7 and the ring 2.9, at 0 degrees it is 13.2 and the ring 20.7.")
def fig(c):
    page(c, FULL, 2.9)
    i = TURN.index(90)
    v, rest = fit_twist(TURN[i:], BY_XTB[i:])
    assert ([round(x, 2) for x in v], round(rest, 2), [round(twist(a, v), 1) for a in (0, 60)]) == ([2.14, -1.19, 11.02], 0.05, [13.2, 0.7])
    f = graph(c, (1.2, 1.35, 12.6, 6.5), (0, 180), (0, 22), range(0, 181, 30), (0, 5, 10, 15, 20), "angle of twist / degree", "energy above the anti shape / (kJ/mol)")
    c.path([f(90, 0), f(180, 0), f(180, 22), f(90, 22)], closed=True, color=None, fill=tint(FIELD, 0.88), layer=BACK)
    words(c, f(135, 0)[0], f(0, 17.6)[1], "fitted here", color=FIELD)
    words(c, f(45, 0)[0], f(0, 17.6)[1], "used there", pos="right")
    through(c, f, [(a, twist(a, v)) for a in range(90, 181, 2)], width=2.0)
    through(c, f, [(a, twist(a, v)) for a in range(0, 91, 2)], width=1.8, dash="dashed")
    computed(c, [f(a, e) for a, e in zip(TURN, BY_XTB)], color=XTB)
    arrow(c, f(4, 13.4), f(4, 19.2), both=True)
    words(c, f(6, 0)[0], f(0, 15.6)[1], "7.5", pos="right")
