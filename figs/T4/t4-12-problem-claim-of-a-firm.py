"""T4, Chapter 12, exercises. A page of a brochure. The firm and its numbers are invented."""

from _t4_12 import CO2_INK, FULL, GREY, MARK, RIGHT, WATER, arrow, figure, mol, page, rect, says, tint, words

H = 2.5


@figure("t4-12-problem-claim-of-a-firm", size=(FULL, H), kind="drawing",
        alt="A page of a brochure with the head 1000 litres of methanol from air. A tank stands in the middle. Three arrows come in: 1.09 tonnes of carbon dioxide, only 4 megawatt hours of electricity, and water. Below stands: Our methanol takes carbon dioxide out of the air. Marked as invented.")
def way(c):
    page(c, FULL, H)
    c.path([(1.1, 0.6), (12.4, 0.6), (12.4, 6.15), (1.1, 6.15)], closed=True, color=GREY, width=1.0, fill="#ffffff")
    c.path([(1.1, 5.3), (12.4, 5.3), (12.4, 6.15), (1.1, 6.15)], closed=True, color=None, width=0, fill=tint(RIGHT, 0.75))
    words(c, 6.75, 5.72, "1000 litres of methanol from air")
    rect(c, 8.6, 2.2, 11.4, 4.5, colour="ink", fill=tint(WATER, 0.75), width=1.5)
    c.path([(8.6, 4.5), (9.3, 4.85), (10.7, 4.85), (11.4, 4.5)], color="ink", width=1.5)
    mol(c, 10.0, 3.75, "CH3OH", 0.26)
    words(c, 10.0, 2.75, "1000 litres")
    for y, text, ink in ((4.55, "1.09 t of carbon dioxide", CO2_INK), (3.55, "only 4 MWh of electricity", "#1D4ED8"), (2.55, "water, and nothing else", WATER)):
        words(c, 1.45, y, text, pos="right", colour=ink)
        arrow(c, [(6.6, y), (8.4, 3.35 + 0.35 * (y - 3.55))], colour=ink, width=1.6)
    words(c, 6.75, 1.25, "Our methanol takes carbon dioxide out of the air.", colour=RIGHT)
    says(c, 13.3, 0.25, "invented")
