"""T4, Chapter 11, fig:btx-bottle-in-grams. From p-xylene and ethene to a bottle of 25 g."""

from _t4_11 import ACID, ENE, GLY, H2O, META, NITRO, PARA, POLY, RING, UNIT, XYL, arrow, bottle, f, figure, page, rect, tint, words

H, W = 3.3, 4.92
N = 25 / UNIT
G = {"x": N * XYL, "a": N * ACID, "e": N * ENE, "g": N * GLY, "w": 2 * N * H2O}
assert [round(G[k], 1) for k in "xaegw"] == [13.8, 21.6, 3.6, 8.1, 4.7]


@figure("t4-11-bottle-in-grams", size=(W, H), kind="drawing", aspect="auto",
        alt="Left above: p-xylene 13.8 grams, then an arrow to acid 21.6 grams. Left below: ethene 3.6 grams, then an arrow to glycol 8.1 grams. Both arrows meet. From there one arrow goes to a bottle of 25 grams, and water, 4.7 grams, leaves downward. The boxes are as high as their masses.")
def draw(c):
    page(c, W, H)
    k = 0.13
    top, low = 5.6, 2.3
    for x, y, m, name, ink in ((1.6, top, G["x"], ["p-xylene"], PARA), (5.0, top, G["a"], ["acid"], RING), (1.6, low, G["e"], ["ethene"], META), (5.0, low, G["g"], ["glycol"], NITRO)):
        h = k * m
        rect(c, x - 0.95, y - h / 2, x + 0.95, y + h / 2, ink, 1.0, tint(ink, 0.7))
        words(c, x, y + h / 2 + 0.32, name)
        words(c, x, y - h / 2 - 0.35, f"{m:.1f} g", colour="mutedtext")
    for y in (top, low):
        arrow(c, [(2.65, y), (3.95, y)], colour="ink")
        words(c, 3.3, y + 0.35, "+ oxygen", colour="mutedtext")
    arrow(c, [(6.05, top), (7.0, 4.15)], colour="ink")
    arrow(c, [(6.05, low), (7.0, 3.65)], colour="ink")
    c.circle((7.2, 3.95), 0.16, color="ink", width=1.0, fill="#ffffff")
    arrow(c, [(7.4, 3.95), (8.2, 3.95)], colour="ink")
    bottle(c, 9.4, 2.15, 4.0, POLY, 0.0)
    words(c, 9.4, 6.65, "bottle")
    words(c, 9.4, 1.8, "25.0 g", colour="mutedtext")
    c.path([(7.2, 3.75), (7.2, 0.95)], arrow="->", width=1.2, color="#2F55E0")
    words(c, 7.2, 0.5, "water, 4.7 g", colour="#2F55E0")
