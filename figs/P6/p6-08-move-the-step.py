"""P6, Chapter 8, fig:qui-move-step. The still picture of the moving figure: three steps over the twelve points."""

from _p6_08 import BEST, FACTOR, FULL, GREY, MANY, SMALL, STONE, THREE_R, WAY, curve, dots, einstein, graph, miss, page, words

from chb.figlib import figure

THREE = ((900, WAY, (225, 11.6), "left"), (1300, FACTOR, (740, 17.4), "center"), (1800, MANY, (520, 7.5), "right"))


@figure("p6-08-move-the-step", size=(FULL, 3.0), kind="graph",
        alt="The twelve heats of diamond with three computed curves. The step of 900 kelvin gives a curve that lies above the points, the one of "
        "1800 kelvin a curve that lies below them. The one of 1300 kelvin goes through them.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.3, 1.35, 12.9, 6.75), (0, 1400), (0, 27), range(0, 1401, 200), range(0, 26, 5), "$T$ / K", "heat in J/(K mol)")
    c.segment(g(0, THREE_R), g(1400, THREE_R), color=GREY, width=1.0, dash="dashed")
    for theta, color, at, pos in THREE:
        curve(c, g, lambda t, s=theta: einstein(s, t), 20, 1400, color, f"{theta} K", at, width=1.8, pos=pos)
    dots(c, g, STONE, r=0.085)
    words(c, *g(30, 22.6), "dots: measured", pos="right", size=SMALL)
    words(c, *g(1390, 2.0), f"best: {BEST} K, misses by {miss(BEST):.1f} J/(K mol)", pos="left", size=SMALL, color=FACTOR)
    assert f"{miss(900):.1f} {miss(1300):.1f} {miss(1800):.1f}" == "4.8 0.5 4.1", (miss(900), miss(1800))
