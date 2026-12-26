"""T1, Chapter 9, Section 1. The account of the boiler as a table with three steps and a sum."""

from _t1_09 import BACK, ENERGY, FULL, GREY, SMOKE, WATER, arrow, figure, page, tint, words

H = 2.35


@figure("t1-09-steps-of-the-account", size=(FULL, H), kind="drawing",
        alt="A table with three steps for one mole of methane. Coming in: cool gas and air to 25 degrees Celsius, 0. Reaction at 25 degrees: minus 802.3 kilojoules. Going out: warm the smoke from 25 to 200 degrees, plus 67.4. The sum is minus 734.9, and a red arrow says that the heat goes out into the water.")
def way(c):
    page(c, FULL, H)
    words(c, 0.4, 5.45, "step", pos="right", colour=GREY)
    words(c, 3.1, 5.45, "what we do", pos="right", colour=GREY)
    words(c, 11.6, 5.45, "kJ", pos="left", colour=GREY)
    rows = (("1 coming in", "bring gas and air to 25 °C", "0", WATER), ("2 reaction", "let 1 mol of methane react at 25 °C", "−802.3", ENERGY),
            ("3 going out", "warm the smoke from 25 to 200 °C", "+67.4", SMOKE))
    for k, (name, what, value, colour) in enumerate(rows):
        y = 4.6 - 0.95 * k
        c.rounded_rect(0.2, y - 0.4, 11.85, y + 0.4, 0.1, color=colour, width=0.8, fill=tint(colour, 0.9), layer=BACK)
        words(c, 0.4, y, name, pos="right", colour=colour)
        words(c, 3.1, y, what, pos="right")
        words(c, 11.6, y, value, pos="left")
    c.segment((0.2, 2.1), (11.85, 2.1), width=1.4)
    words(c, 0.4, 1.6, "sum", pos="right")
    words(c, 3.1, 1.6, "minus: it goes out, into the water", pos="right", colour=ENERGY)
    words(c, 11.6, 1.6, "−734.9", pos="left", colour=ENERGY)
    arrow(c, [(12.0, 1.6), (13.3, 1.6)], "energy", width=1.8)
    words(c, 0.4, 0.5, "1 mol of methane, 20 percent excess air, 0.40 mol of oxygen and 9.03 mol of nitrogen in the smoke", pos="right", colour="mutedtext")
