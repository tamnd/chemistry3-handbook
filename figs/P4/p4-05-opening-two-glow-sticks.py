"""P4, Chapter 5, fig:war-opening. Two glow sticks, one in ice water and one in warm water, after minutes and on the next evening."""

from _p4_05 import COLD, FULL, INK, NIGHT, WARM, WATER, card, cup, page, stick, text

from chb.figlib import figure

H = 2.7


def ice(c, x, y):
    for dx, dy, a in ((-0.52, 0.02, 0.0), (0.38, 0.05, 0.08), (-0.05, -0.02, -0.06)):
        c.path([(x + dx - 0.2, y + dy - 0.2 - a), (x + dx + 0.2, y + dy - 0.2 + a), (x + dx + 0.2 - a, y + dy + 0.18), (x + dx - 0.2 - a, y + dy + 0.18)],
               closed=True, width=0.6, color=WATER, fill="white")


@figure("p4-05-opening-two-glow-sticks", size=(FULL, H), kind="drawing",
        alt="Two pictures of the same two glow sticks in glasses. A few minutes later: the stick in warm water is bright and the one in ice "
            "water is dull. The next evening: the warm one is dark, and the cold one still glows.")
def opening(c):
    page(c, FULL, H)
    for x0, words, lights in ((0.1, "a few minutes later", (1.0, 0.25)), (6.95, "the next evening", (0.0, 0.18))):
        card(c, x0, 0.55, x0 + 6.4, 6.1, color=INK, fill=NIGHT, r=0.2)
        text(c, x0 + 3.2, 6.45, words)
        for x, light, name, col in ((x0 + 1.75, lights[0], "warm water", WARM), (x0 + 4.65, lights[1], "ice water", COLD)):
            top = cup(c, x, 1.0, 2.1, 4.5, 0.8, edge="white")
            stick(c, x - 0.05, 2.75, light, length=2.7, w=0.36, turn=78)
            if col == COLD:
                ice(c, x, top)
            text(c, x, 0.2, name, col)
