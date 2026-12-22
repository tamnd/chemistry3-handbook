"""F2, Chapter 3, fig:eha-splash-and-task. A thin glove for a drop that should not come, and a thick long one for contact."""

from _f2_03 import GLOVE, LIQUID, SKIN, STEEL, drop, limbs, open_hand, pinch_hand, place

from chb.figlib import FULL, figure, tint


@figure("f2-03-splash-glove-task-glove", size=(FULL, 2.4), kind="drawing",
        alt="a: a hand in a thin short glove with one drop on it, and beside it a second hand that pulls a glove off at the wrist, with the words: after a drop, off at once. b: a "
            "hand in a thick glove that goes far up the arm, and below it a shallow bath of liquid; beside it a card with the words: material from the chart, time on: 10:15.")
def two_jobs(c):
    c.view(0, 13.4, 0, 6.0)
    c.text((0.1, 5.7), "(a)", pos="right", gap=0)
    open_hand(c, (1.9, 1.75), 1.75, arm=0.9)
    drop(c, (1.95, 2.7), 0.15)
    c.path([(3.15, 2.6), (3.85, 2.6)], width=1.0, arrow="->")
    open_hand(c, (4.75, 3.0), 1.1, angle=0, arm=1.4)
    pinch_hand(c, (5.05, 2.55), 0.72, angle=-20, arm=0.6)
    c.text((4.9, 0.75), "off at once", gap=0, color=LIQUID)
    c.segment((7.0, 0.2), (7.0, 5.8), color="light", width=0.8)
    c.text((7.25, 5.7), "(b)", pos="right", gap=0)
    # the bath, and a long thick glove that comes from above
    c.polygon([(7.5, 0.4), (10.3, 0.4), (10.3, 1.5), (7.5, 1.5)], fill=tint(LIQUID, 0.65), color=None)
    at = (8.75, 3.2)
    limbs(c, [((0, -1.35), (0, 0.1), 0.24, 0.24)], at, 1.6, 180, fill=tint(SKIN, 0.6), edge=SKIN)
    c.polygon(place([(-0.4, -1.0), (0.4, -1.0), (0.31, 0.1), (-0.31, 0.1)], at, 1.6, 180), fill=tint(GLOVE, 0.1), color="ink", width=1.2)
    limbs(c, [((0, 0.05), (0, 0.6), 0.31, 0.42), ((-0.2, 0.25), (-0.6, 0.68), 0.19, 0.15), ((-0.27, 0.8), (-0.33, 1.38), 0.14, 0.13), ((-0.02, 0.85), (-0.02, 1.5), 0.14, 0.13),
              ((0.26, 0.8), (0.32, 1.35), 0.14, 0.13)], at, 1.6, 180, fill=tint(GLOVE, 0.1), edge="ink")
    c.segment((7.5, 1.5), (10.3, 1.5), color=LIQUID, width=0.8)
    c.path([(7.5, 2.1), (7.5, 0.4), (10.3, 0.4), (10.3, 2.1)], width=1.1)
    c.rounded_rect(10.65, 2.75, 13.35, 4.85, 0.12, fill="white", color=STEEL, width=0.8)
    for y, words in ((4.45, "material:"), (3.85, "from the chart"), (3.2, "on at 10:15")):
        c.text((10.85, y), words, pos="right", gap=0)
