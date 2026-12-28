"""T4, Chapter 7: one cell hall, one buyer for all chlorine, a tank for the soda."""

from _t4_07 import arrow, CHLORINE_INK, GREY, page, says, SODA_INK, tint, unit, words, works

from chb.figlib import FULL, figure

H = 2.4


@figure("t4-07-problem-two-markets", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A works makes 1000 tonnes of chlorine a day, all of it goes to a maker of pipes. It makes 1128 tonnes of caustic soda a day. They run into a tank that can hold 5000 tonnes and holds 440 now. 900 tonnes a day leave the tank for buyers.")
def f(c):
    page(c, FULL, H)
    works(c, 0.6, 2.2, 1.25)
    words(c, 1.8, 1.7, "cell hall")
    arrow(c, [(3.3, 3.8), (4.4, 4.9), (9.9, 4.9)], colour=CHLORINE_INK)
    words(c, 6.9, 5.25, "chlorine, 1000 t a day", colour=CHLORINE_INK)
    unit(c, 11.6, 4.9, "maker of pipes", w=3.0, h=0.95, colour=CHLORINE_INK)
    arrow(c, [(3.3, 2.7), (6.3, 2.7)], colour=SODA_INK)
    words(c, 4.75, 3.35, ["caustic soda,", "1128 t a day"], colour=SODA_INK)
    y0, y1 = 1.4, 3.9
    c.polygon([(6.5, y0), (8.5, y0), (8.5, y0 + (y1 - y0) * 440 / 5000), (6.5, y0 + (y1 - y0) * 440 / 5000)], fill=tint(SODA_INK, 0.4), color=None)
    c.path([(6.5, y1), (6.5, y0), (8.5, y0), (8.5, y1)], color="ink", width=1.4)
    words(c, 7.5, 2.75, ["holds 5000 t,", "now 440 t"])
    words(c, 7.5, 0.95, "tank")
    arrow(c, [(8.6, 1.6), (10.0, 1.6)], colour=SODA_INK)
    unit(c, 11.6, 1.6, ["buyers of soda", "900 t a day"], w=3.0, h=1.2, colour=SODA_INK)
    says(c, 13.3, 0.35, "invented")
