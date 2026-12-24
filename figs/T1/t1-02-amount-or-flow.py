"""T1, Chapter 2, Section 1. Twelve numbers, sorted under the jug and under the tap."""

from _t1 import GREY, page, words
from _t1_02 import card, jug, stream, tap

from chb.figlib import FULL, figure

H = 3.1
JUG = ("20 t of milk", "500 mL", "600 L in a tank", "4 million spoons", "62 kg of dry bread")
TAP = ("7.5 L/min", "449 kg/h", "6.93 mol/s", "100 m³ of air each hour", "0.94 m³/s of oil", "80,836 m³ a day")
assert len(JUG) + len(TAP) + 1 == 12


@figure("t1-02-amount-or-flow", size=(FULL, H), kind="drawing",
        alt="A table with two columns. Under the jug stand five amounts: 20 tonnes of milk, 500 millilitres, 600 litres in a tank, 4 million spoons, 62 kilograms of dry bread. Under the tap stand six flows: 7.5 litres per minute, 449 kilograms per hour, 6.93 moles per second, 100 cubic metres of air each hour, 0.94 cubic metres of oil per second, 80,836 cubic metres a day. Below, between the two, stands one with a question mark: the town uses 9000 tonnes of water.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 1.45, 6.6, 7.7, None, GREY)
    card(c, 6.85, 1.45, 13.3, 7.7, None, GREY)
    jug(c, 1.0, 5.95, 1.05, 1.35, 0.55, marks=3)
    words(c, 4.2, 6.7, "How much?")
    tap(c, 8.0, 6.45, 0.62, wall=1.5)
    stream(c, 8.0, 5.95, 6.45, 0.08)
    words(c, 11.0, 6.7, "How much each hour?")
    for k, t in enumerate(JUG):
        words(c, 3.37, 5.3 - 0.68 * k, t)
    for k, t in enumerate(TAP):
        words(c, 10.07, 5.45 - 0.68 * k, t)
    card(c, 2.6, 0.2, 10.85, 1.2, None, "#6D28D9", 0.93)
    words(c, 6.73, 0.7, "The town uses 9000 t of water. In what time?", colour="#6D28D9")
