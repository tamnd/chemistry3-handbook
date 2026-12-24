"""T1, Chapter 1. A text about a waterworks and its flow sheet. The moving figure is interactive/pla-text-to-drawing."""

from _t1 import page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.15
TEXT = ["(a) Water comes from a river, and a salt solution is stirred into it.",
        "(b) The cloudy water flows into a calm basin. The flakes sink, and mud is drawn off.",
        "(c) The water from the top goes through a bed of sand, which holds back the last flakes.",
        "(d) The clear water leaves for the town."]


@figure("t1-01-text-to-drawing", size=(FULL, H), kind="drawing",
        alt="Four sentences about a waterworks, and under them its flow sheet. Three boxes stand in a row: mix, settle, filter. The streams are 1 river water, 2 salt solution, 3 cloudy water, 4 mud, 5 settled water, 6 flakes and 7 clear water. The letters of the sentences stand at the parts that they give.")
def way(c):
    page(c, FULL, H)
    for k, t in enumerate(TEXT):
        words(c, 0.1, 7.65 - 0.45 * k, t, pos="right")
    s = Sheet(c)
    y = 2.7
    for key, x in (("mix", 3.3), ("settle", 6.8), ("filter", 10.3)):
        s.unit(key, x, y, key, w=1.6, h=0.95)
    s.go(1, (0.9, y), "mix", "river water", where=(0.1, y + 0.6, "right"))
    s.go(2, (3.3, 4.75), "mix", "salt solution", into="top", where=(3.6, 4.55, "right"))
    s.go(3, "mix", "settle", "cloudy water", where=(5.05, y + 0.72, "center"))
    s.go(4, "settle", (6.8, 0.75), "mud", out="bottom", kind="gone", where=(7.1, 0.9, "right"))
    s.go(5, "settle", "filter", "settled water", where=(8.55, y + 0.72, "center"))
    s.go(6, "filter", (10.3, 0.75), "flakes", out="bottom", kind="gone", where=(10.6, 0.9, "right"))
    s.go(7, "filter", (12.9, y), "clear water", where=(13.35, y + 0.6, "left"))
    for x, t in ((3.3, "(a)"), (6.8, "(b)"), (10.3, "(c)")):
        words(c, x - 0.45, y - 0.75, t, colour="mutedtext")
    words(c, 12.3, y - 0.6, "(d)", colour="mutedtext")
