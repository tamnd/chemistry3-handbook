"""T2, Chapter 3, fig:cdc-thin-wire-paradox. The heat that leaves 1 m of a thin wire against the thickness of its coat."""

from _t2_03 import BRICK, FULL, GREY, HEAT, MARK, STILL, falls, figure, graph, page, pipe, says, tint, words


@figure("t2-03-thin-wire-paradox", size=(FULL, 2.9), kind="graph",
        alt="A curve of the heat from one metre of a thin wire. With no coat it is 2.5 watts. It rises to 4.2 watts at a coat of 3 millimetres and then falls "
            "slowly. A dashed line marks the value of the bare wire.")
def views(c):
    page(c, FULL, 2.9)
    loss = lambda mm: pipe(mm / 1000, 0.001, 0.04, 10, 40)          # noqa: E731
    g = graph(c, (1.3, 1.4, 12.8, 6.2), (0, 20), (0, 5), [0, 3, 5, 10, 15, 20], [0, 1, 2, 3, 4, 5], "thickness of the coat in mm", "heat from 1 m of wire in W")
    c.segment(g(0, loss(0)), g(20, loss(0)), color=GREY, width=1.1, dash="dashed")
    c.path([g(x / 20, loss(x / 20)) for x in range(401)], color=HEAT, width=2.0)
    c.circle(g(0, loss(0)), 0.1, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
    c.circle(g(3, loss(3)), 0.1, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
    c.segment(g(3, 0), g(3, loss(3)), color=GREY, width=0.6, dash="dashed")
    words(c, *g(3.4, loss(3) + 0.38), "most heat at 3 mm: 4.2 W", pos="right", colour=HEAT)
    words(c, *g(6, loss(0) - 0.33), "bare wire: 2.5 W", pos="right", colour="mutedtext")
    # the wire from its end, bare and with a coat
    for x, r, name in ((9.0, 0.0, "bare"), (11.2, 0.48, "coat")):
        m = (x, 2.45)
        if r:
            c.circle(m, 0.16 + r, fill=tint(STILL, 0.8), color=STILL, width=0.9)
        c.circle(m, 0.16, fill=BRICK, color=BRICK, width=0.8, layer=MARK)
        words(c, x, 1.63, name)
    says(c, 13.2, 0.25, "computed")
