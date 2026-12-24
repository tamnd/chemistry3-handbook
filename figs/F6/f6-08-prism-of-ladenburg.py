"""F6, Chapter 8, fig:smo-prism. The prism of six carbon atoms, seen twice, with one coloured corner."""

from _f6_08 import FULL, GREY, SOURCE, arrow, canvas, figure, prism, say


@figure("f6-08-prism-of-ladenburg", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two triangles one above the other, with their corners joined: a prism with six corners. One corner is coloured. Between the two drawings stands an arrow with the word turn. In the second drawing the prism lies on a side face like a tent, and the coloured corner is at another place. Hidden edges are dashed.")
def two(c):
    canvas(c, FULL, 1.95)
    prism(c, 2.3, 2.85, 1.35, {1: "B"}, turn=12, tilt=22)
    prism(c, 8.0, 2.75, 1.35, {1: "B"}, turn=28, tilt=16, lie=True)
    arrow(c, (4.5, 2.8), (5.8, 2.8), SOURCE)
    say(c, 5.15, 3.15, "turn", color=SOURCE)
    say(c, 2.3, 0.35, "upright")
    say(c, 8.0, 0.35, "like a tent")
    say(c, 10.45, 3.7, ["6 corners, all equal;", "each one holds 3 others", "and has 1 unit left"], pos="right")
    say(c, 10.45, 2.0, "dashed: behind", pos="right", color=GREY)
