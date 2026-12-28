"""T4, Chapter 7: the pairs of prices with which a works just lives."""

from _t4_07 import CHLORINE_INK, dot, FILL, graph, GREY, page, says, SODA_INK, tint, words, WRONG

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-07-two-prices", size=(FULL, H), aspect="auto", kind="graph",
        alt="Price of chlorine to the right from minus 100 to 600 euros, price of caustic soda upwards from 0 to 700 euros. A falling straight line: all pairs that bring 600 euros. Point A at 300 and 266 euros, point B at 100 and 443 euros. Below the line the works loses money. To the left of zero the works pays somebody to take the chlorine.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (-100, 600), (0, 700), (1.7, 1.35, 9.2, 5.7), (-100, 0, 100, 200, 300, 400, 500, 600), (0, 200, 400, 600), "price of 1 t of chlorine, euros", "price of 1 t of caustic soda, euros", down=0.75)
    line = lambda p: (600 - p) / 1.128
    c.polygon([f(-100, 0), f(600, 0), f(-100, line(-100))], fill=tint(WRONG, 0.93), color=None, layer=FILL)
    c.path([f(-100, line(-100)), f(600, 0)], color=SODA_INK, width=1.8)
    c.segment(f(0, 0), f(0, 700), color=GREY, width=0.9, dash="dashed")
    for name, p in (("A", 300), ("B", 100)):
        dot(c, *f(p, line(p)), "invented", SODA_INK, 3)
        words(c, f(p, 0)[0] + 0.3, f(0, line(p))[1] + 0.3, name)
    words(c, 4.4, 2.1, "loses money", colour=WRONG)
    words(c, 11.4, 5.0, ["A: chlorine 300,", "soda 266"])
    words(c, 11.4, 3.8, ["B: chlorine 100,", "soda 443"])
    words(c, 11.4, 2.5, ["left of zero: the works", "pays for each tonne", "that is taken away"], colour=CHLORINE_INK)
    says(c, 13.3, 0.35, "invented prices and costs")
