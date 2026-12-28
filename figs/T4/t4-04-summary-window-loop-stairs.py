"""T4, Chapter 4, summary. The three answers of a plant to one trouble."""

from _t4_04 import FAST, FULL, RIGHT, ROUND, STEEL, arrow, figure, page, panel, tint, words

H = 2.7


@figure("t4-04-summary-window-loop-stairs", size=(FULL, H), kind="drawing",
        alt="Three cards. The window: not too cold, not too hot, not too much pressure, about 400 to 530 degrees and 100 to 300 bar. The loop: a small part reacts in one pass, and the rest goes round, 15 percent become 95. The stairs: warm in the bed, cool between the beds, 3 to 18 percent in three beds.")
def way(c):
    page(c, FULL, H)
    cards = (("the window", RIGHT, ["not too cold,", "not too hot"]), ("the loop", ROUND, ["15 percent in one pass,", "95 in the plant"]), ("the stairs", FAST, ["warm in the bed,", "cool between two beds"]))
    for k, (title, ink, lines) in enumerate(cards):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.1, x + 4.25, 6.7, title, colour=ink)
        words(c, x + 2.12, 0.85, lines, line=0.45)
        if k == 0:
            c.polygon([(x + 1.1, 2.3), (x + 3.1, 3.3), (x + 3.1, 5.2), (x + 1.1, 5.2)], fill=tint(RIGHT, 0.7), color=RIGHT, width=2.0)
        elif k == 1:
            c.rounded_rect(x + 1.55, 2.2, x + 2.7, 3.2, 0.1, color=STEEL, width=1.2, fill=tint(STEEL, 0.7))
            arrow(c, [(x + 0.2, 2.7), (x + 1.5, 2.7)], "mass")
            arrow(c, [(x + 2.7, 2.7), (x + 4.05, 2.7)], "mass")
            arrow(c, [(x + 3.3, 2.75), (x + 3.3, 4.7), (x + 0.9, 4.7), (x + 0.9, 2.8)], "round")
        else:
            c.path([(x + 0.7, 2.0), (x + 3.4, 3.2)], color=FAST, width=2.4)
            c.path([(x + 3.4, 3.2), (x + 1.3, 3.2)], color="#1864AB", width=1.4, dash="dotted")
            c.path([(x + 1.3, 3.2), (x + 2.9, 4.1)], color=FAST, width=2.4)
            c.path([(x + 2.9, 4.1), (x + 1.1, 4.1)], color="#1864AB", width=1.4, dash="dotted")
            c.path([(x + 1.1, 4.1), (x + 2.4, 5.0)], color=FAST, width=2.4)
