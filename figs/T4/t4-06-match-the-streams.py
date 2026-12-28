"""T4, Chapter 6, Section 6. Six streams and the lines between them."""

from _t4_06 import COOL, ENERGY, FULL, GREY, figure, page, says, tint, words

H = 2.9
LEFT = (("gas of the fire", "924 to 420 °C", "3.9 MW"), ("gas behind the last bed", "434 to 200 °C", "1.8 MW"), ("acid of the towers", "100 to 70 °C", "4.4 MW"))
RIGHT = (("water of the town", "50 to 80 °C", "3.0 MW"), ("water that boils", "250 °C", "3.9 MW"), ("water for the boiler", "100 to 250 °C", "1.5 MW"))
JOIN = ((0, 1), (1, 2), (2, 0))


@figure("t4-06-match-the-streams", size=(FULL, H), kind="apparatus",
        alt="Three boxes on the left with what must be cooled: gas of the fire from 924 to 420 degrees Celsius, 3.9 megawatts; gas behind the last bed from 434 to 200, 1.8 megawatts; acid of the towers from 100 to 70, 4.4 megawatts. Three boxes on the right with what would like heat: water of the town from 50 to 80, 3.0 megawatts; water that boils at 250, 3.9 megawatts; water for the boiler from 100 to 250, 1.5 megawatts. Lines join the fire gas to the boiling water, the last gas to the water for the boiler and the acid to the town.")
def way(c):
    page(c, FULL, H)
    ys = (5.35, 3.35, 1.35)
    words(c, 2.4, 6.65, "must be cooled", colour=ENERGY)
    words(c, 11.0, 6.65, "would like heat", colour=COOL)
    for x, rows, ink in ((2.4, LEFT, ENERGY), (11.0, RIGHT, COOL)):
        for y, row in zip(ys, rows):
            c.rounded_rect(x - 2.2, y - 0.8, x + 2.2, y + 0.8, 0.12, color=ink, width=1.2, fill=tint(ink, 0.92))
            words(c, x, y, list(row), line=0.45)
    for a, b in JOIN:
        c.path([(4.7, ys[a]), (8.7, ys[b])], color=GREY, width=1.6, arrow="->")
    says(c, 13.3, 0.2, "computed, and the town is invented")
