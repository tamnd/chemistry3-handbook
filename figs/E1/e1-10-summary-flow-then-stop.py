"""E1, Chapter 10, fig:glu-summary. First flow, then stop: four ways and the tape."""

from _e1_10 import CHAIN, GLUE, GLUE_EDGE, NITROGEN, OXYGEN, WATER, area, box, ground, hills, page, tint, words

from chb.figlib import FULL, figure

WAYS = ((["it loses", "water"], "wall paint, wood glue", WATER), (["it takes up", "oxygen"], "linseed oil", OXYGEN), (["small molecules", "join"], "two tubes, instant glue", CHAIN),
        (["it gets", "cold"], "hot glue", NITROGEN), (["never", "completely"], "tape", GLUE_EDGE))


@figure("e1-10-summary-flow-then-stop", size=(FULL, 3.1), kind="story",
        alt="Left, first flow: yellow liquid between two rough grey sides fills all valleys. From there five arrows go to five boxes, then stop. It loses water: wall paint, wood glue. It takes up oxygen: "
            "linseed oil. Small molecules join: two tubes, instant glue. It gets cold: hot glue. Never completely: tape.")
def flow(c):
    page(c, FULL, 3.1)
    x0, x1 = 0.1, 4.0
    low, up = hills(x0, x1, 3.0, 0.25, seed=5, waves=3), hills(x0, x1, 4.4, 0.25, seed=9, waves=3)
    area(c, low + up[::-1], GLUE)
    ground(c, low, 2.1)
    ground(c, up, 5.3)
    words(c, 2.05, 3.7, "liquid")
    words(c, 2.05, 5.85, "1. First flow:")
    words(c, 2.05, 1.5, ["it touches both", "sides everywhere"])
    words(c, 9.6, 7.35, "2. Then stop:")
    for k, (how, who, colour) in enumerate(WAYS):
        y = 6.35 - 1.27 * k
        c.arrow((4.15, 3.7 + 0.22 * (2 - k)), (5.65, y), color="ink", width=1.2)
        box(c, 5.75, y - 0.53, 9.3, y + 0.53, fill=tint(colour, 0.88), color=colour, dash="dashed" if k == 4 else "solid")
        words(c, 7.52, y, how)
        words(c, 9.55, y, who, pos="right", gap=0)
