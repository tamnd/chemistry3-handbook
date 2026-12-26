"""P6, Chapter 12, fig:ups-force. The pull of a chain against the distance of its ends."""

from _p6_12 import FACTOR, FULL, GREY, MARK, SMALL, WAY, graph, page, pull_for, space, tanh, words

from chb.figlib import figure


@figure("p6-12-force-against-length", size=(FULL, 3.0), kind="graph",
        alt="The pull in kT/b from 0 to 10 against the length as a part of the full length. Two curves rise slowly and climb steeply "
        "near 1. The chain in space needs more pull than the chain on a line. Dashed straight lines show the soft springs.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.4, 1.35, 11.2, 6.6), (0, 1.0), (0, 10), (0, 0.2, 0.4, 0.6, 0.8, 1.0), (0, 2, 4, 6, 8, 10),
              "$\\langle x\\rangle/(Nb)$", "pull $f$ in $kT/b$")
    for law, color, dash, top in ((tanh, WAY, "dashed", 3.6), (space, FACTOR, None, 10)):
        pts = [g(law(top * i / 300), top * i / 300) for i in range(301)]
        c.path(pts, color=color, width=2.0, **({"dash": dash} if dash else {}))
    c.path([g(tanh(y), y) for y in (3.6, 4, 5, 7, 10)], color=WAY, width=2.0, dash="dashed")
    c.segment(g(0, 0), g(1, 3), color=GREY, width=1.0, dash="dotted")
    words(c, *g(0.60, 4.2), "in space", pos="left", color=FACTOR)
    words(c, *g(0.80, 0.75), "on a line", pos="right", color=WAY)
    words(c, *g(0.28, 1.75), "slope 3", pos="left", size=SMALL, color=GREY)
    for law, color, y in ((tanh, WAY, pull_for(0.5, tanh)), (space, FACTOR, pull_for(0.5))):
        c.circle(g(0.5, y), 0.09, color=color, width=1.6, fill="white", layer=MARK)
    assert f"{pull_for(0.5, tanh):.2f}" == "0.55"
    words(c, *g(0.5, 2.35), "1.80", size=SMALL, color=FACTOR)
    words(c, *g(0.5, 1.02), "0.55", size=SMALL, color=WAY)
