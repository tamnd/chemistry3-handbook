"""T1, Chapter 9, check question of Section 2. Four sentences that mean one of the two heating values."""

from _t1_09 import FULL, GREY, figure, page, tint, words

H = 2.5


@figure("t1-09-check-which-value", size=(FULL, H), kind="drawing",
        alt="Four cards with sentences. A, from a bill: 1 cubic metre is 10.6 kilowatt hours. B, from a brochure: efficiency 106 percent. C, from a laboratory: burned in a closed steel vessel, with the water liquid at the end. D, from a report: the smoke leaves with 150 degrees Celsius, 6 percent go with the smoke and 94 into the water.")
def way(c):
    page(c, FULL, H)
    cards = (("A", "from a bill", ["1 m³ of natural gas", "= 10.6 kWh"]), ("B", "from a brochure", ["“Efficiency 106 percent”"]),
             ("C", "from a laboratory", ["burned in a closed steel vessel,", "the water is liquid at the end"]),
             ("D", "from a report", ["smoke with 150 °C: 6 percent go", "with it, 94 go into the water"]))
    for k, (name, where, lines) in enumerate(cards):
        x, y = 0.15 + 6.7 * (k % 2), 3.3 - 3.05 * (k // 2)
        c.rounded_rect(x, y, x + 6.45, y + 2.8, 0.15, color=GREY, width=1.0, fill="white")
        c.circle((x + 0.55, y + 2.3), 0.32, color="ink", width=1.0, fill=tint(GREY, 0.85))
        words(c, x + 0.55, y + 2.3, name)
        words(c, x + 1.1, y + 2.3, where, pos="right", colour=GREY)
        words(c, x + 3.22, y + 1.05, lines, line=0.5)
