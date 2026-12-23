"""E1, Chapter 13, fig:cla-dose-ladder. Caffeine in things from the kitchen, and two amounts of the European authority (2015)."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, WARN, note, quad

from chb.figlib import FULL, figure, tint

THINGS = (("filter coffee, 200 mL", 90), ("espresso, 60 mL", 80), ("energy drink, 250 mL", 80), ("black tea, 220 mL", 50), ("cola, 355 mL", 40),
          ("dark chocolate, 50 g", 25), ("milk chocolate, 50 g", 10))


@figure("e1-13-dose-ladder", size=(FULL, 2.75), kind="graph",
        alt="Bars for the caffeine in seven things, in milligrams: filter coffee 90, espresso 80, energy drink 80, black tea 50, cola 40, dark chocolate 25, milk "
            "chocolate 10. The axis goes to 400. A dashed line at 200 is the amount at one time, and one at 400 the amount over a day, for a healthy adult.")
def ladder(c):
    page(c, FULL, 2.75)
    x0, y0, up = 4.1, 1.15, 0.0215
    for v in range(0, 401, 100):
        c.segment((x0 + up * v, y0), (x0 + up * v, y0 + 4.5), color=tint(GREY, 0.65), width=0.6)
        note(c, x0 + up * v, y0 - 0.3, str(v), "center")
    c.segment((x0, y0), (x0 + up * 410, y0), width=1.0)
    for k, (name, mg) in enumerate(THINGS):
        y = y0 + 4.05 - 0.6 * k
        quad(c, x0, y - 0.18, x0 + up * mg, y + 0.18, color=FRONT, width=0.9, fill=tint(FRONT, 0.5))
        note(c, x0 - 0.15, y, name, "left")
        note(c, x0 + up * mg + 0.12, y, str(mg), colour=FRONT)
    for v, words, colour in ((200, ["at one time,", "healthy adult"], BACK_SIDE), (400, ["over one day,", "healthy adult"], WARN)):
        c.segment((x0 + up * v, y0), (x0 + up * v, y0 + 4.55), color=colour, width=1.3, dash="dashed")
        note(c, x0 + up * v, y0 + 5.2, words, "center", colour)
    note(c, x0 + up * 200, 0.3, "caffeine, in mg", "center", "mutedtext")
