"""E2, Chapter 6: the account of carbon in 2024, with what went in and where it went."""

from _e2_06 import AIR, FINE, FULL, LIFE, SOIL, STUFF, WATER, card, figure, flow, page, tint, words

H = 3.3
K = 0.21


@figure("e2-06-carbon-account-2024", size=(FULL, H), kind="drawing",
        alt="Two wide arrows go into a box of air from the left: fossil carbon and cement 10.3, and change of the land 1.3. Three hollow arrows go out to the right: stays in the air 7.9, into the sea 3.4, into plants and soil 1.9. Under them stands the gap, minus 1.7.")
def draw(c):
    page(c, FULL, H)
    card(c, 5.0, 1.75, 8.0, 7.4, fill=tint(AIR, 0.82))
    words(c, 6.5, 7.75, "2024")
    words(c, 6.5, 4.85, "11.6 in")
    words(c, 6.5, 4.3, "13.2 found")
    for y, v, a, b, color in ((5.4, 10.3, "coal, oil, gas", "and cement", STUFF), (2.6, 1.3, "change of the land", "(forest cut and grown)", SOIL)):
        flow(c, (3.2, y), (4.95, y), K * v, color=color)
        words(c, 0.15, y + 0.5, a, color, pos="right", size=FINE)
        words(c, 0.15, y + 0.05, b, color, pos="right", size=FINE)
        words(c, 0.15, y - 0.48, f"{v}", color, pos="right")
    for y, v, a, color in ((6.0, 7.9, "stays in the air", AIR), (3.95, 3.4, "into the sea", WATER), (2.5, 1.9, "into plants and soil", LIFE)):
        flow(c, (8.05, y), (9.95, y), K * v, source=False, color=color)
        words(c, 10.15, y + 0.25, a, color, pos="right", size=FINE)
        words(c, 10.15, y - 0.25, f"{v}", color, pos="right")
    c.segment((0.15, 1.35), (13.3, 1.35), color="muted", width=0.6)
    words(c, 6.73, 0.9, r"gap: $11.6 - 7.9 - 3.4 - 1.9 = -1.6$, printed as $-1.7$ from longer numbers")
    words(c, 6.73, 0.35, "all in GtC", size=FINE)
