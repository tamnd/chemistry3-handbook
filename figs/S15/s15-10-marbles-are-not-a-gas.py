"""S15, Chapter 10, fig:lit-marbles-are-not-a-gas. Things that touch, and a gas."""

from _s15 import MARK, TWO, page
from _s15_10 import WOOD, litre, words

from chb.figlib import FULL, figure, tint


@figure("s15-10-marbles-are-not-a-gas", size=(FULL, 3.35), kind="drawing",
        alt="First row: forty marbles in a small crate and forty melons in a large one; in each crate the things touch. Second row: two equal boxes with five molecules of hydrogen and five molecules of carbon dioxide, far apart.")
def draw(c):
    page(c, FULL, 3.35)
    for x, r, name in ((2.6, 0.1, "40 marbles"), (10.4, 0.29, "40 melons")):
        w, y = 16 * r, 5.15
        for i in range(8):
            for j in range(5):
                c.circle((x - w / 2 + r + 2 * r * i, y + r + 2 * r * j), r, width=0.6, fill=tint(TWO if r < 0.2 else "#15803D", 0.55))
        c.path([(x - w / 2 - 0.05, y + 10 * r + 0.12), (x - w / 2 - 0.05, y - 0.05), (x + w / 2 + 0.05, y - 0.05), (x + w / 2 + 0.05, y + 10 * r + 0.12)], width=1.5, color=WOOD)
        words(c, x, y - 0.42, name)
    c.segment((0.3, 4.3), (13.1, 4.3), color="muted", width=0.5, dash="dashed")
    for x, g, name in ((2.6, "H2", "hydrogen"), (10.4, "CO2", "carbon dioxide")):
        litre(c, x - 1.55, 0.85, 3.1, {g: 5}, seed=5, r=0.17, gap=0.4)
        words(c, x, 0.45, name)
    words(c, 6.3, 6.7, ["the size", "decides"], color=MARK)
    words(c, 6.3, 2.6, ["the number", "decides"], color=MARK)
