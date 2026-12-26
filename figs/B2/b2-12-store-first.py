"""B2, Chapter 12: two ways to store CO2 before the round."""

from _b2_12 import LEAF, SUN, WALL, arrow, beads, bow, lines, page, panel, words

from chb.figlib import FULL, figure

H = 3.1


@figure("b2-12-store-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: maize with two rooms side by side. In the outer cell CO2 is set on a three and makes a four. The four goes to the inner cell and gives CO2 to the round, and a three goes "
            "back. Right: a cactus cell at night with open pore stores CO2 as acid, and by day with a shut pore the acid gives CO2 to the round.")
def store(c):
    page(c, FULL, H)
    words(c, 3.3, 7.5, "maize: two rooms")
    words(c, 10.15, 7.5, "a cactus: two times")
    # maize
    panel(c, 0.1, 0.9, 3.25, 7.05, LEAF, 0.95)
    panel(c, 3.45, 0.9, 6.55, 7.05, LEAF, 0.86)
    words(c, 1.67, 6.7, "outer cell", "mutedtext")
    words(c, 5.0, 6.7, "inner cell", "mutedtext")
    arrow(c, (0.6, 5.9), (1.05, 5.0), "ink", 1.6)
    words(c, 0.8, 6.0, "CO₂", pos="right")
    beads(c, 1.0, 4.6, 4, (3,), 0.4, 0.14)
    words(c, 1.6, 4.05, "a four")
    arrow(c, (2.55, 4.6), (3.95, 4.6), LEAF, 1.8)
    beads(c, 4.15, 4.6, 4, (3,), 0.4, 0.14)
    arrow(c, (5.45, 4.3), (5.45, 3.35), LEAF, 1.8)
    words(c, 5.6, 3.95, "CO₂", pos="right")
    c.circle((5.35, 2.25), 0.85, fill="white", color=LEAF, width=1.6)
    lines(c, 5.35, 2.25, ["the", "round"])
    beads(c, 1.2, 2.3, 3, (), 0.4, 0.14)
    words(c, 1.6, 1.75, "a three")
    bow(c, (4.3, 4.25), (2.4, 2.45), -0.25, "mutedtext", 1.2)
    bow(c, (0.95, 2.45), (0.95, 4.3), 0.35, "mutedtext", 1.2)
    # the cactus
    panel(c, 6.95, 0.9, 10.05, 7.05, WALL, 0.72)
    panel(c, 10.25, 0.9, 13.35, 7.05, SUN, 0.88)
    words(c, 8.5, 6.7, "night: pore open")
    words(c, 11.8, 6.7, "day: pore shut")
    for x, gap in ((8.5, 0.35), (11.8, 0.03)):
        for s in (-1, 1):
            c.rounded_rect(x + s * gap if s > 0 else x - gap - 0.7, 6.0, x + s * gap + 0.7 if s > 0 else x - gap, 6.25, 0.1, fill=LEAF, color=LEAF, width=0.8)
    arrow(c, (8.5, 6.4), (8.5, 5.15), "ink", 1.6)
    words(c, 8.65, 5.6, "CO₂", pos="right")
    beads(c, 7.9, 4.7, 4, (3,), 0.4, 0.14)
    words(c, 8.5, 4.15, "malic acid")
    c.rounded_rect(7.3, 1.35, 9.7, 3.0, 0.3, fill="#F5E9A8", color="#A16207", width=1.2)
    lines(c, 8.5, 2.18, ["store:", "it gets sour"])
    arrow(c, (8.5, 3.85), (8.5, 3.1), "mutedtext", 1.3)
    c.rounded_rect(10.55, 4.05, 12.95, 5.35, 0.3, fill="#FBF7DD", color="#A16207", width=1.2)
    lines(c, 11.75, 4.7, ["store:", "it gets empty"])
    arrow(c, (11.8, 3.95), (11.8, 3.2), LEAF, 1.8)
    words(c, 11.95, 3.6, "CO₂", pos="right")
    c.circle((11.8, 2.25), 0.85, fill="white", color=LEAF, width=1.6)
    lines(c, 11.8, 2.25, ["the", "round"])
    words(c, 3.3, 0.45, "at the same time, side by side", "mutedtext")
    words(c, 10.15, 0.45, "in the same cell, one after the other", "mutedtext")
