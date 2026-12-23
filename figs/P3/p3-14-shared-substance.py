"""P3, Chapter 14, fig:cou-shared-substance. Three rows: who makes, what is shared, and who takes."""

from _p3_14 import FULL, OXYGEN, PAY, UP, figure, page, tint, words

H = 2.75
ROWS = (("furnace", ["tin ore", "splits"], ["oxygen"], ["carbon", "burns"], OXYGEN),
        ("cell", ["ATP becomes", "ADP"], ["phosphate", "group"], ["sugar becomes", "sugar phosphate"], "#0F6868"),
        ("battery", ["zinc", "dissolves"], ["electrons", "through a wire"], ["copper ions", "become metal"], "#86198F"))


@figure("p3-14-shared-substance", size=(FULL, H), kind="map",
        alt="Three rows of boxes. In a furnace tin ore gives oxygen and carbon takes it. In a cell ATP gives a phosphate group and sugar takes it. In a battery zinc gives electrons, a wire "
            "carries them, and copper ions take them.")
def shared(c):
    page(c, FULL, H)
    for x, t in ((3.6, "one makes it"), (7.6, "what they share"), (11.6, "the other takes it")):
        words(c, (x, 6.65), t, colour="mutedtext")
    for j, (where, gives, what, takes, colour) in enumerate(ROWS):
        y = 5.4 - 2.05 * j
        words(c, (0.1, y), where, pos="right")
        for x, t, col, strong in ((3.6, gives, UP if j != 1 else PAY, False), (7.6, what, colour, True), (11.6, takes, PAY if j != 1 else UP, False)):
            w = 2.7 if not strong else 2.5
            c.rounded_rect(x - w / 2, y - 0.6, x + w / 2, y + 0.6, 0.6 if strong else 0.12, color=col, fill=tint(col, 0.72 if strong else 0.92), width=1.4 if strong else 0.8)
            words(c, (x, y), t)
        c.arrow((4.95, y), (6.3, y), color=colour, width=1.4)
        c.arrow((8.9, y), (10.2, y), color=colour, width=1.4)
