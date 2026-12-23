"""S1, Chapter 7, fig:stk-metal-family. Two hoops, one inside the other: metal, and metal that sticks."""

from _s1 import Art, box, oval, page, thing, tube
from _s1_07 import can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-metal-family", size=(FULL, 3.5), kind="drawing",
        alt="A big blue hoop with the word metal. Inside it lies a small orange hoop with the word sticks. The small hoop holds an iron pan and a steel can. The big hoop also holds, outside "
            "the small one, an aluminium can, a red-brown copper pot and a gold ring.")
def metal_family(c):
    page(c, FULL, 3.5)
    a = Art(c)
    a.shape(oval((6.73, 4.05), 6.6, 3.95, n=120), "#EAF1FA", "#3F78B5", 3.0)
    a.shape(oval((3.95, 3.75), 3.1, 2.75, n=100), "#FBE9DE", "#C2562E", 3.0)
    a.word((6.73, 7.25), "metal")
    a.word((3.95, 5.7), "sticks")
    thing(Art(c, (2.75, 3.1), 0.85), "pan", "metal")
    a.word((2.75, 2.6), "iron")
    can(Art(c, (5.45, 2.75), 0.85), "steel")
    a.word((5.35, 2.25), "steel")
    can(Art(c, (8.6, 4.15), 0.85), "aluminium")
    a.word((8.75, 3.65), "aluminium")
    b, line = Art(c, (11.15, 4.65), 0.8), "#6E3216"          # a pot of copper
    b.shape(tube([(-1.0, 1.0), (-1.5, 0.9), (-1.0, 0.65)], 0.16), "#C8703C", line, 1.1)
    b.shape(tube([(1.0, 1.0), (1.5, 0.9), (1.0, 0.65)], 0.16), "#C8703C", line, 1.1)
    b.shape(box(-1.0, 0.0, 1.0, 1.3, 0.2), "#C8703C", line, 1.3)
    b.stroke([(-0.7, 0.35), (-0.45, 1.0)], "#F3C3A0", 2.6, soft=False)
    b.shape(oval((0, 1.3), 1.0, 0.18), "#8A4722", line, 1.2)
    a.word((11.15, 4.15), "copper")
    d = Art(c, (9.3, 1.95))
    d.shape(oval((0, 0), 0.62, 0.62, n=60), "#F0C43C", "#8A6A1E", 1.3)
    d.shape(oval((0, 0), 0.4, 0.4, n=60), "#EAF1FA", "#8A6A1E", 1.1)
    d.stroke([(-0.45, 0.18), (-0.2, 0.46)], "#FFFFFF", 2.0, soft=False)
    a.word((10.65, 1.95), "gold")
