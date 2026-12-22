"""F2, Chapter 1, fig:rsk-cut-the-way. Four ways to lower the risk of one knife, and the link that each of them changes."""

from _f2_01 import CLOTH, STEEL, WATER, WOOD, hand, knife, table, tint

from chb.figlib import FULL, figure

CARROT = "#E07A1F"


@figure("f2-01-cut-the-way", size=(FULL, 3.0), panels=4, cols=2, kind="drawing",
        alt="Four drawings. A: a peeler with a small guarded blade takes the place of the knife. B: the knife stands dry in its block, and the bowl of washing water is empty of "
            "blades. C: a board lies on a wet cloth, and the fingers of the hand that holds the carrot are bent back behind the blade. D: a hand in a "
            "thick glove holds the carrot.")
def cut_the_way(a, b, d, e):
    for c, cap in ((a, "the thing: a peeler"), (b, "the way: never in the water"), (d, "the way: a board that stays"), (e, "the body: a glove")):
        c.view(-3.6, 3.6, -0.2, 2.9)
        c.caption = cap
        table(c, -3.4, 3.4, 0, legs=False)

    def carrot(c, x0=-2.0, x1=0.6, y=0.25):
        c.path([(x0, y + 0.18), (x0 + 0.3, y + 0.02), (x1, y), (x1 + 0.15, y + 0.21), (x1, y + 0.48), (x0 + 0.3, y + 0.36)], closed=True, fill=tint(CARROT, 0.3),
               color=CARROT, width=0.8)
    # the peeler
    carrot(a, -2.2, 0.9, 0.05)
    a.path([(0.05, 0.62), (0.2, 0.98), (0.75, 1.02), (0.92, 0.6)], width=1.8, color=STEEL)
    a.segment((0.05, 0.6), (0.92, 0.6), width=2.2, color=tint(STEEL, 0.4))
    a.path([(0.48, 1.0), (2.2, 2.0)], width=5.0, color=WOOD)
    hand(a, (1.0, 1.55), 24, 0.75, CLOTH[0])
    # the block, and a bowl without a knife
    knife(b, (-1.35, 0.35), 118, 0.85)
    b.polygon([(-1.15, 0.02), (-0.75, 0.3), (-1.45, 1.7), (-2.4, 1.25), (-1.75, 0.02)], fill=tint(WOOD, 0.35), color=WOOD, width=1.0)
    b.path([(0.35, 1.25), (0.62, 0.05), (2.5, 0.05), (2.77, 1.25)], closed=True, fill=tint(WATER, 0.62), color=None)
    b.path([(0.28, 1.4), (0.6, 0.03), (2.52, 0.03), (2.84, 1.4)], width=1.5)
    for i in range(8):
        b.circle((0.55 + 0.29 * i, 1.28 + 0.09 * (i % 3)), 0.2, fill="white", color=tint(WATER, 0.3), width=0.6)
    # the board on a wet cloth
    d.path([(-2.9, 0.02), (2.3, 0.02), (2.2, 0.14), (-2.8, 0.14)], closed=True, fill=tint(WATER, 0.4), color=WATER, width=0.7)
    d.rounded_rect(-2.6, 0.15, 2.0, 0.35, 0.05, fill=tint(WOOD, 0.65), color=WOOD, width=0.8)
    carrot(d, -2.4, 0.2, 0.36)
    knife(d, (0.0, 0.62), 24, 0.95)
    hand(d, (1.6, 1.32), 30, 0.62, CLOTH[0])
    skin = "#C98F62"
    d.path([(-0.42, 0.86), (-0.36, 1.22), (-0.7, 1.5), (-1.3, 1.62), (-1.9, 1.92), (-2.1, 1.5), (-1.45, 1.12), (-1.0, 0.98), (-0.72, 1.02), (-0.62, 0.86)], closed=True,
           fill=tint(skin, 0.55), color=skin, width=0.9)
    d.path([(-1.85, 1.98), (-2.12, 1.45), (-2.8, 1.75), (-2.55, 2.3)], closed=True, fill=tint(CLOTH[0], 0.35), color=CLOTH[0], width=0.8)
    # the glove
    e.rounded_rect(-2.6, 0.02, 2.0, 0.22, 0.05, fill=tint(WOOD, 0.65), color=WOOD, width=0.8)
    carrot(e, -2.4, 0.2, 0.23)
    knife(e, (0.0, 0.5), 24, 0.95)
    hand(e, (1.6, 1.2), 30, 0.62, CLOTH[0])
    hand(e, (-0.5, 0.72), 155, 0.8, CLOTH[0], glove=STEEL)
