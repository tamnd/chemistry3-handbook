"""T4, Chapter 8: a model of the rock of the world sorted by its cost, the still picture of reserve-over-use"""

from _t4_08 import dot, graph, GREY, page, PHOSPHATE_INK, RIGHT, says, tint, words

from chb.figlib import FULL, figure

H = 2.8


@figure("t4-08-reserve-over-use", size=(FULL, H), aspect="auto", kind="graph",
        alt="Price of the rock from 0 to 250 dollars a tonne to the right, billion tonnes of rock that pay upwards from 0 to 300. A curve that rises slowly, then fast, then slower. A filled dot at 100 dollars and 74 billion tonnes, today. A dashed line at 300: all rock that is known. At 150 dollars the curve stands at 157 billion tonnes, at 60 dollars at 20.")
def f(c):
    page(c, FULL, H)
    def pays(p, all_rock=300.0, half=145.1):
        return all_rock * p ** 3 / (p ** 3 + half ** 3)


    assert round(pays(100)) == 74 and round(pays(150)) == 157 and round(pays(60)) == 20
    f = graph(c, (0, 250), (0, 320), (1.5, 1.5, 9.6, 6.0), (0, 50, 100, 150, 200, 250), (0, 50, 100, 150, 200, 250, 300), "price of the rock, dollars a tonne", "rock that pays, billion tonnes", down=0.75)
    c.polygon([f(0, 0)] + [f(p, pays(p)) for p in range(0, 101, 4)] + [f(100, 0)], fill=tint(PHOSPHATE_INK, 0.7), color=None)
    c.path([f(p, pays(p)) for p in range(0, 251, 5)], color=PHOSPHATE_INK, width=1.8)
    c.segment(f(0, 300), f(250, 300), color=GREY, width=1.1, dash="dashed")
    c.segment(f(100, 0), f(100, 74), color=PHOSPHATE_INK, width=1.0, dash="dashed")
    dot(c, *f(100, 74), "measured", PHOSPHATE_INK, 3.4)
    words(c, f(96, 0)[0], f(0, 96)[1], "today", pos="left")
    words(c, f(80, 0)[0], f(0, 14)[1], "reserve", colour=PHOSPHATE_INK)
    words(c, f(180, 0)[0], f(0, 75)[1], ["there, but it", "does not pay"], colour=GREY)
    words(c, 9.8, f(0, 300)[1], ["all that we know of:", "more than 300"], pos="right", colour=GREY)
    for y, price in ((4.05, 60), (3.05, 100), (2.05, 150)):
        words(c, 9.95, y, [f"at {price} dollars", f"{pays(price):.0f}: {pays(price) / 0.24:.0f} years"], pos="right", colour=PHOSPHATE_INK if price == 100 else "ink")
    says(c, 13.3, 0.35, "model, only the two values at 100 dollars and for all rock have a source")
