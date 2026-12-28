"""T4, Chapter 3, Section 2. A furnace with tubes, cut open. It shows an idea, and no size can be read from it."""

from _t4_03 import ENERGY, FULL, GONE, GREY, MASS, METAL, NICKEL, arrow, figure, furnace, page, rect, rings, says, tint, words

H = 3.2


@figure("t4-03-tubes-in-a-furnace", size=(FULL, H), kind="apparatus",
        alt="A furnace cut open, with flames between three upright tubes. Methane and steam come from above, carbon monoxide and hydrogen leave below, and the smoke of the fire leaves through a chimney of its own. On the right one tube is drawn larger: it is filled with rings of nickel on a ceramic body, and heat comes through its wall from both sides.")
def way(c):
    page(c, FULL, H)
    xs = furnace(c, 1.2, 2.0, 6.2, 5.6)
    c.path([(xs[0], 5.9), (xs[0], 6.7), (xs[-1], 6.7), (xs[-1], 5.9)], color=MASS, width=1.6)
    c.segment((xs[1], 5.9), (xs[1], 6.7), color=MASS, width=1.6)
    arrow(c, [(0.3, 6.7), (xs[0], 6.7)], "mass")
    words(c, 0.3, 7.15, "methane and steam", pos="right", colour=MASS)
    c.path([(xs[0], 1.7), (xs[0], 1.1), (xs[-1], 1.1), (xs[-1], 1.7)], color=MASS, width=1.6)
    c.segment((xs[1], 1.7), (xs[1], 1.1), color=MASS, width=1.6)
    arrow(c, [(xs[-1], 1.1), (6.7, 1.1)], "mass")
    words(c, 6.8, 1.1, "CO, H₂, rest", pos="right", colour=MASS)
    rect(c, 0.9, 4.6, 1.2, 5.1, width=1.0, fill=tint(METAL, 0.6))
    arrow(c, [(0.9, 4.85), (0.15, 4.85)], "gone")
    words(c, 0.1, 5.35, "smoke", pos="right", colour=GONE)
    arrow(c, [(0.2, 2.45), (1.15, 2.45)], "mass", colour=GREY)
    words(c, 0.1, 3.05, ["gas,", "air{}"], pos="right", colour=GREY)
    c.path([(xs[2] + 0.2, 4.2), (9.3, 6.6)], color=GREY, width=0.6, dash="dashed")
    c.path([(xs[2] + 0.2, 3.4), (9.3, 1.4)], color=GREY, width=0.6, dash="dashed")
    rect(c, 9.4, 1.4, 11.3, 6.6, width=0.1, colour=None, fill=tint(METAL, 0.45))
    rect(c, 9.6, 1.4, 11.1, 6.6, colour=None, fill="#ffffff")
    for x in (9.4, 9.6, 11.1, 11.3):
        c.segment((x, 1.4), (x, 6.6), width=1.0)
    rings(c, 9.65, 1.5, 11.05, 6.5, step=0.46, r=0.19)
    arrow(c, [(10.35, 7.4), (10.35, 6.7)], "mass")
    arrow(c, [(10.35, 1.3), (10.35, 0.65)], "mass")
    for y in (2.6, 4.0, 5.4):
        arrow(c, [(12.45, y), (11.45, y)], "energy")
        arrow(c, [(8.3, y), (9.3, y)], "energy")
    words(c, 12.35, 6.55, ["rings with", "nickel"], colour=NICKEL)
    words(c, 12.35, 1.85, ["heat through", "the wall"], colour=ENERGY)
    says(c, 13.3, 0.3, "drawn as an idea, without a scale")
