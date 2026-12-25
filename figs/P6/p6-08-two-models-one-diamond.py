"""P6, Chapter 8, fig:qui-two-models. Both models over the twelve points of diamond, and their cold ends."""

from _p6_08 import FACTOR, FULL, GREY, SMALL, STONE, THREE_R, WAY, curve, debye, dots, einstein, graph, log10, page, ten, words

from chb.figlib import figure


@figure("p6-08-two-models-one-diamond", size=(FULL, 3.0), kind="graph",
        alt="Left: heat of diamond from 0 to 1300 kelvin with twelve dots and two curves that lie close together. Right: the cold end from 50"
        " to 300 kelvin by powers of ten. There the curve of one step falls far below the one of all tones.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.1, 1.35, 6.9, 6.7), (0, 1300), (0, 27), [0, 400, 800, 1200], range(0, 26, 5), "$T$ / K", "heat in J/(K mol)")
    c.segment(g(0, THREE_R), g(1300, THREE_R), color=GREY, width=0.9, dash="dashed")
    curve(c, g, lambda t: einstein(1300, t), 30, 1300, FACTOR, "one step", (560, 11.5), width=1.7)
    curve(c, g, lambda t: debye(1860, t), 30, 1300, WAY, "all tones", (560, 9.2), width=1.7, dash="dashed")
    dots(c, g, STONE, r=0.07)
    h = graph(
        c,
        (8.5, 1.35, 12.9, 6.7),
        (50, 300),
        (-4, 1),
        [50, 100, 150, 200, 250, 300],
        range(-4, 2),
        "$T$ / K",
        "the cold end",
        yticklabels=[ten(p) for p in range(-4, 2)],
    )
    curve(c, h, lambda t: log10(einstein(1300, t)), 76, 300, FACTOR, width=1.7)
    curve(c, h, lambda t: log10(debye(1860, t)), 50, 300, WAY, width=1.7, dash="dashed")
    dots(c, h, [(t, log10(q)) for t, q in STONE if t < 300], r=0.07)
    words(c, *h(106, 0.3), "0.302", pos="left", size=SMALL, color=WAY)
    words(c, *h(112, -2.1), "0.0095", pos="right", size=SMALL, color=FACTOR)
    assert f"{debye(1860, 100):.3f} {einstein(1300, 100):.4f}" == "0.302 0.0095"
