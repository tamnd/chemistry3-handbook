"""T1, Chapter 8, a problem. The steam of a small works in one hour. One stream has no number."""

from _t1 import ENERGY, GONE, arrow, page, words
from _t1_08 import MASS, WATER, valve
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.9


@figure("t1-08-problem-steam-net", size=(FULL, H), kind="drawing",
        alt="A flow sheet for one hour. A boiler makes 1000 kilograms of dry steam of 180 degrees Celsius. 600 kilograms go to a dryer. 400 kilograms go through a valve, where water of 20 degrees is sprayed in, with a question mark for its amount, and then as steam of 120 degrees to a pan. Water comes back to the boiler: 600 kilograms of 180 degrees from the dryer and 400 kilograms of 120 degrees from the pan. The rest is let out.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("boiler", 1.75, 3.9, "boiler", w=1.7, h=1.3, strong=True)
    s.unit("dryer", 10.2, 5.7, "dryer", w=1.8, h=0.95)
    s.unit("pan", 10.2, 2.9, "pan", w=1.8, h=0.95)
    arrow(c, [(1.75, 6.3), (1.75, 4.55)], "energy")
    words(c, 1.95, 5.95, "heat", pos="right", colour=ENERGY)
    c.path([(2.6, 4.15), (4.2, 4.15)], color=MASS, width=1.5)
    c.circle((4.2, 4.15), 0.07, color=MASS, fill=MASS)
    arrow(c, [(4.2, 4.15), (4.2, 5.7), (9.3, 5.7)], "mass", width=1.5)
    arrow(c, [(4.2, 4.15), (4.2, 2.9), (9.3, 2.9)], "mass", width=1.5)
    valve(c, 5.2, 2.9, 0.3)
    words(c, 3.35, 4.5, "1000 kg")
    words(c, 4.45, 4.15, "dry steam, 180 °C", pos="right", colour="mutedtext")
    words(c, 6.7, 6.05, "600 kg")
    words(c, 5.0, 2.35, "400 kg")
    arrow(c, [(6.7, 3.85), (6.7, 2.95)], colour=WATER, width=1.4)
    words(c, 6.9, 3.6, "water of 20 °C, ? kg", pos="right", colour=WATER)
    words(c, 7.95, 2.5, "steam, 120 °C", colour="mutedtext")
    arrow(c, [(11.1, 5.7), (12.9, 5.7), (12.9, 0.55), (1.35, 0.55), (1.35, 3.25)], "mass", width=1.3)
    arrow(c, [(10.2, 2.42), (10.2, 1.25), (2.05, 1.25), (2.05, 3.25)], "mass", width=1.3)
    words(c, 6.0, 1.58, "400 kg of water, 120 °C")
    words(c, 6.0, 0.88, "600 kg of water, 180 °C")
    arrow(c, [(10.2, 1.25), (12.0, 1.25)], "gone", width=1.3)
    words(c, 11.35, 1.62, "the rest", colour=GONE)
