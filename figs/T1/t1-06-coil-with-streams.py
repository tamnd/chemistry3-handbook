"""T1, Chapter 6, Section 5. The cold coil as a box, for 1 kg of dry air."""

from _t1 import GREY, WATER, page, words
from _t1_06 import at_percent
from _t1_flowsheet import Sheet, Streams

from chb.figlib import FULL, figure

H = 3.3
IN, OUT = round(at_percent(30, 70), 1), round(at_percent(10, 100), 1)
DATA = Streams({1: {"dry air": 1000, "water": IN}, 2: {"dry air": 1000, "water": OUT}, 3: {"water": round(IN - OUT, 1)}}).close([1], [2, 3])
assert (IN, OUT, DATA[3]["water"]) == (18.8, 7.6, 11.2)


@figure("t1-06-coil-with-streams", size=(FULL, H), kind="drawing",
        alt="A flow sheet of a cold coil with the dotted line of the account round it. Stream 1 comes in with 1000 grams of dry air and 18.8 grams of water, at 30 degrees Celsius and 70 percent. Stream 2 leaves with 1000 grams of dry air and 7.6 grams of water, at 10 degrees and 100 percent. Stream 3 is 11.2 grams of liquid water.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("coil", 6.73, 6.0, "", w=2.6, h=1.7)
    c.path([(5.75, 6.62), (7.6, 6.62), (7.6, 6.21), (5.85, 6.21), (5.85, 5.8), (7.6, 5.8), (7.6, 5.39), (5.75, 5.39)], color=WATER, width=2.6)
    words(c, 6.73, 7.55, "cold coil")
    s.around("coil", pad=0.35)
    s.go(1, (2.3, 6.0), "coil", at=0.45)
    s.go(2, "coil", (11.2, 6.0), at=0.55)
    s.go(3, "coil", (6.73, 3.75), out="bottom", colour=WATER, at=0.6)
    words(c, 2.2, 6.0, ["moist air", "30 °C, 70 \\%"], pos="left", gap=0)
    words(c, 11.3, 6.0, ["cold air", "10 °C, 100 \\%"], pos="right", gap=0)
    words(c, 7.15, 4.0, "liquid water", pos="right", colour=WATER)
    DATA.table(c, (3.4, 2.95), ["dry air", "water"], digits=1, left=["dry air, g", "water, g"])
    words(c, 0.2, 3.3, "for 1 kg of dry air", pos="right", gap=0, colour=GREY)
