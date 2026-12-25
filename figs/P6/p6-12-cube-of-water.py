"""P6, Chapter 12, fig:ups-cube. A cube of 10 nm in a glass of water, and how often it has which temperature."""

from _p6_12 import BACK, ENERGY, FULL, GREY, WAY, arrow, bell, cube_wobble, curve, graph, page, rect, tint, under, words

from chb.figlib import figure


@figure("p6-12-cube-of-water", size=(FULL, 2.9), kind="drawing",
        alt="Left: a glass of water with a tiny square marked in it, and beside it the cube, 10 nm wide, with arrows of heat through "
        "its sides in both directions. Right: a bell of the temperature from 23.4 to 26.6 degrees with a spread of 0.54.")
def f(c):
    page(c, FULL, 2.9)
    c.path([(0.4, 6.0), (0.55, 2.2), (2.35, 2.2), (2.5, 6.0)], width=1.4)
    c.path([(0.44, 5.3), (0.56, 2.25), (2.34, 2.25), (2.46, 5.3)], closed=True, color=None, fill=tint(WAY, 0.85), layer=BACK)
    c.segment((0.44, 5.3), (2.46, 5.3), color=WAY, width=1.0)
    rect(c, 1.4, 3.6, 1.56, 3.76, color=ENERGY, width=1.2)
    c.segment((1.56, 3.76), (3.9, 5.05), color=GREY, width=0.6, dash="dashed")
    c.segment((1.56, 3.6), (3.9, 2.85), color=GREY, width=0.6, dash="dashed")
    words(c, 1.45, 1.6, "25 °C")
    x, y, a, d = 3.9, 2.85, 1.9, 0.65
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=WAY, width=1.3, fill=tint(WAY, 0.8))
    c.path([(x, y + a), (x + d, y + a + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, color=WAY, width=1.3, fill=tint(WAY, 0.9))
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, color=WAY, width=1.3, fill=tint(WAY, 0.7))
    words(c, x + a / 2, y + a / 2, "10 nm")
    arrow(c, (x + 1.2, y + a + d + 0.75), (x + 1.2, y + a + 0.35), color=ENERGY, width=1.6)
    arrow(c, (x + 1.8, y + a + 0.35), (x + 1.8, y + a + d + 0.75), color=ENERGY, width=1.6)
    arrow(c, (x + 0.6, y - 0.65), (x + 0.6, y + 0.3), color=ENERGY, width=1.6)
    arrow(c, (x + 1.3, y + 0.3), (x + 1.3, y - 0.65), color=ENERGY, width=1.6)
    words(c, x + 1.1, 1.6, "heat in, heat out", color=ENERGY)
    s = cube_wobble(1e-8)
    assert f"{s:.2f}" == "0.54"
    g = graph(c, (7.7, 1.9, 13.0, 6.0), (23.2, 26.8), (0, 1.15), (24, 25, 26), [], "temperature in °C", "how often")
    under(c, g, lambda t: bell(t, 25, s), 25 - s, 25 + s, ENERGY)
    curve(c, g, lambda t: bell(t, 25, s), 23.2, 26.8, ENERGY, width=1.8)
    words(c, *g(25.75, 0.8), "spread", pos="right")
    words(c, *g(25.75, 0.68), "0.54 °C", pos="right")
