"""T1, Chapter 5, Section 4. Loops, and what comes in with the feed and finds no way out."""

from _t1 import BACK, GONE, page, tint, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 3.35
ROWS = [("ammonia plant", "nitrogen, hydrogen", "argon"), ("dish water", "water", "fat and crumbs"), ("fountain", "water", "lime"),
        ("paper mill", "water, old paper", "dissolved matter, dye"), ("cooling tower", "water", "salts"), ("fish tank", "water, food", "nitrate")]


@figure("t1-05-what-collects", size=(FULL, H), kind="drawing",
        alt="A table with three columns: the loop, what comes in and has a way out, and the visitor that stays. Ammonia plant: nitrogen and hydrogen; argon. Dish water: water; fat and crumbs. Fountain: water; lime. Paper mill: water and old paper; dissolved matter and dye. Cooling tower: water; salts. Fish tank: water and food; nitrate.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 0.15, 13.3, 8.35)
    for x, t in ((0.6, "the loop"), (4.6, "what is used, or leaves"), (9.35, "the visitor that stays")):
        words(c, x, 7.85, t, pos="right", gap=0, colour="mutedtext")
    c.segment((0.4, 7.45), (13.05, 7.45), width=0.9)
    for k, (a, b, v) in enumerate(ROWS):
        y = 6.85 - 1.13 * k
        words(c, 0.6, y, a, pos="right", gap=0)
        words(c, 4.6, y, b, pos="right", gap=0)
        c.rounded_rect(9.1, y - 0.36, 13.05, y + 0.36, 0.12, color=GONE, width=0.9, fill=tint(GONE, 0.8), layer=BACK)
        words(c, 9.35, y, v, pos="right", gap=0)
        if k < len(ROWS) - 1:
            c.segment((0.4, y - 0.56), (8.8, y - 0.56), color="light", width=0.7)
