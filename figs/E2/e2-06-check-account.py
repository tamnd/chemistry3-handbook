"""E2, Chapter 6: an invented account of carbon with one missing number."""

from _e2_06 import AIR, FINE, FULL, LIFE, SOIL, STUFF, WATER, card, figure, flow, page, tint, words

H = 2.3
K = 0.17


@figure("e2-06-check-account", size=(FULL, H), kind="drawing",
        alt="A box of air. Two full arrows go in from the left, 10.0 and 1.0. Three hollow arrows go out to the right: stays in the air 5.0, into the sea 3.0, into plants and soil with a question mark.")
def draw(c):
    page(c, FULL, H)
    card(c, 5.2, 0.4, 8.0, 5.2, fill=tint(AIR, 0.82))
    words(c, 6.6, 2.8, "an invented year")
    words(c, 6.6, 5.5, "GtC in a year", size=FINE)
    for y, v, a, color in ((3.6, 10.0, "old carbon", STUFF), (1.5, 1.0, "change of the land", SOIL)):
        flow(c, (3.4, y), (5.15, y), K * v, color=color)
        words(c, 0.15, y + 0.27, a, color, pos="right", size=FINE)
        words(c, 0.15, y - 0.27, f"{v:.1f}", color, pos="right")
    for y, v, a, color in ((4.4, 5.0, "stays in the air", AIR), (2.8, 3.0, "into the sea", WATER), (1.3, 3.0, "into plants and soil", LIFE)):
        flow(c, (8.05, y), (9.95, y), K * v, source=False, color=color)
        words(c, 10.15, y + 0.25, a, color, pos="right", size=FINE)
        words(c, 10.15, y - 0.27, f"{v:.1f}" if color != LIFE else "?", color, pos="right")
