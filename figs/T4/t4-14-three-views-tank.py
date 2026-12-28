"""T4, Chapter 14, fig:rtk-three-views-tank. A tank of ammonia behind a fence: from the road, between the molecules of the air, and in one line of a public record."""

from _t4_14 import BACK, FENCE, FULL, GREY, figure, house, layer, page, plant, pt, rect, row, tint, words


@figure("t4-14-three-views-tank", size=(FULL, 2.75), kind="three-views",
        alt="Three views of a tank with ammonia. What you see: a tank and a hall behind a fence, and a house in front. What the molecules do: a few ammonia molecules between many molecules of nitrogen and oxygen. What the record says: one line with the substance, the year, and 3.1 tonnes to the air, estimated.")
def views(c):
    page(c, FULL, 2.75)
    for x0, x1, title in ((0.1, 4.4, "What you see"), (4.55, 8.95, "What the molecules do"), (9.1, 13.45, "What the record says")):
        c.rounded_rect(x0, 0.1, x1, 6.85, 0.15, color=GREY, width=0.9, fill=tint(GREY, 0.94), layer=BACK)
        words(c, (x0 + x1) / 2, 6.5, title)
    row(c, 0.35, 4.15, 1.6, "ink")
    plant(c, 1.75, 1.6, 1.35)
    FENCE(c, 0.4, 3.0, 1.6, 0.6)
    house(c, 3.65, 1.6, 0.8)
    words(c, 2.25, 0.5, "A tank behind a fence.")
    for x, y, what, turn in ((5.1, 5.5, "N2", 20), (6.3, 5.75, "O2", 80), (7.4, 5.4, "N2", 130), (8.35, 5.8, "N2", 60), (5.2, 2.0, "N2", 75), (6.4, 1.7, "N2", 10), (7.6, 1.95, "O2", 30), (8.3, 3.0, "N2", 100), (5.05, 3.75, "O2", 0),
                             (6.75, 3.6, "N2", 45)):
        pt.molecule(c, (x, y), what, r=0.21, turn=turn)
    for x, y, turn in ((6.05, 4.6, 0), (7.75, 4.15, 70), (6.0, 2.75, 200)):
        pt.molecule(c, (x, y), "NH3", r=0.23, turn=turn)
    words(c, 6.75, 0.9, "Ammonia between")
    words(c, 6.75, 0.5, "the gases of the air.")
    for i, (a, b) in enumerate((("substance", "ammonia"), ("year", "2024"), ("to the air", "3.1 t"), ("to the water", "0 t"), ("how known", "estimated"))):
        y = 5.55 - 0.78 * i
        rect(c, 9.3, y - 0.36, 13.25, y + 0.36, colour=GREY, fill="#FFFFFF", k=0, width=0.7, layer=BACK)
        words(c, 9.4, y, a, pos="right", colour="mutedtext", gap=0)
        words(c, 13.15, y, b, pos="left", gap=0)
    words(c, 11.27, 0.9, "One line of a list.")
    words(c, 11.27, 0.5, "The numbers are invented.")
