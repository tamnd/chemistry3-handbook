"""T4, Chapter 1, Section 6. One litre and ten cubic metres in vessels of the same shape."""

from _t4_01 import ENERGY, FULL, GREY, MASS, arrow, drum, figure, page, rect, says, skin, tint, words

H = 3.0
SMALL, LARGE = skin(1), skin(10000)
K = 0.0195                                   # centimetres of the page for one centimetre
assert round(SMALL[1]) == 554 and round(LARGE[1], 1) == 25.7


@figure("t4-01-flask-and-hall", size=(FULL, H), kind="drawing",
        alt="Two cylinders on one scale. The small one holds 1 litre and is 10.8 centimetres wide, the large one holds 10 cubic metres and is 2.34 metres wide. Under each vessel a square shows the skin for one litre: 554 square centimetres for the small one and 25.7 for the large one.")
def way(c):
    page(c, FULL, H)
    base = 2.55
    drum(c, 2.0, base, K * SMALL[0], K * SMALL[0], MASS, 0.3, 0.7)
    drum(c, 5.7, base, K * LARGE[0], K * LARGE[0], MASS, 0.65)
    c.segment((0.4, base), (8.6, base), color=GREY, width=1.0)
    words(c, 2.0, 3.35, ["1 litre", "10.8 cm wide"])
    words(c, 5.7, base + 2.1, ["10,000 litres", "2.34 m wide"])
    for a in ((3.35, 5.0), (3.35, 4.0)):
        arrow(c, [a, (a[0] - 0.9, a[1])], "energy")
    for a in ((8.05, 5.0), (8.05, 4.0)):
        arrow(c, [a, (a[0] + 0.9, a[1])], "energy")
    words(c, 2.0, 6.3, "one scale", colour="mutedtext")
    k = 0.085
    for x, s, n in ((10.4, SMALL[1], "554 cm²"), (12.6, LARGE[1], "25.7 cm²")):
        w = k * s ** 0.5
        rect(c, x - w / 2, 3.2, x + w / 2, 3.2 + w, colour=ENERGY, width=1.1, fill=tint(ENERGY, 0.75))
        words(c, x, 2.8, n, colour=ENERGY)
    words(c, 11.5, 6.0, ["the skin for one litre,", "small vessel and large one"], colour=ENERGY)
    words(c, 6.7, 1.45, ["The volume is 10,000 times as large, each length 21.5 times,", "and a litre has 21.5 times less skin."])
    says(c, 13.2, 0.3, "our round numbers, computed for two cylinders")
