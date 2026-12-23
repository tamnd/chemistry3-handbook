"""S1, Chapter 1, fig:cho-problem-kitchen. Problem: a kitchen wall. Which two things have one material?"""

from _s1 import Art, box, ground, page, pot, spoon, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-01-problem-kitchen", size=(FULL, 3.0), kind="drawing",
        alt="A kitchen. On a shelf stand a white cup and a white teapot. A grey pan and a grey spoon hang on the wall, and a red spoon with dots hangs "
            "beside them. A brown chair with grain and a brown door with grain are on the floor.")
def problem_kitchen(c):
    page(c, FULL, 3.0)
    ground(c, 0.05, 0.05, 13.41, 7.57, floor=1.1)
    a = Art(c)
    thing(Art(c, (2.3, 1.1), 2.1), "door", "wood")
    a.shape(box(4.6, 4.95, 9.3, 5.2, 0.05), "#8A9099", "#46505C", 1.0)       # the shelf
    thing(Art(c, (5.5, 5.2), 0.78), "cup", "pottery")
    pot(Art(c, (8.0, 5.2), 0.55), "pottery")
    thing(Art(c, (6.6, 0.9), 1.35), "chair", "wood")
    for x, m in ((9.9, "metal"), (10.9, "plastic")):
        spoon(Art(c, (x, 6.7), 0.62, turn=180), m)
    thing(Art(c, (12.1, 6.1), 0.72, turn=-90), "pan", "metal")
