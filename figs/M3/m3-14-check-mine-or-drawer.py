"""M3, Chapter 14, fig:las-check-mine. Gold in a tonne of an invented ore and in a tonne of phones without cells: 0.030 g in 110 g (embodied-energy)."""

from _m3_14 import FULL, GOLD, GREY, figure, page, rect, says, tint, words

PHONES = 0.030 / 110 * 1e6
assert round(PHONES) == 273


@figure("m3-14-check-mine-or-drawer", size=(FULL, 2.1), kind="graph",
        alt="Two bars. One tonne of an invented ore holds 5 grams of gold. One tonne of old phones without their cells holds 270 grams.")
def mine(c):
    page(c, FULL, 2.1)
    s = 7.6 / 300
    for y, v, lines, word in ((3.6, 5, ["one tonne of ore,", "invented"], "5 g"), (1.9, PHONES, ["one tonne of phones", "without their cells"], "270 g")):
        words(c, 3.9, y, lines, pos="left", gap=0, line=0.44)
        rect(c, 4.2, y - 0.45, 4.2 + s * v, y + 0.45, colour=GOLD, fill=tint(GOLD, 0.45))
        words(c, 4.4 + s * v, y, word, pos="right", gap=0, colour=GOLD)
    c.segment((4.2, 1.2), (4.2, 4.3), color=GREY, width=1.0)
    words(c, 8.0, 4.8, "gold in one tonne", colour="mutedtext")
    says(c, 13.2, 0.45, "invented (ore) and computed (phones)")
