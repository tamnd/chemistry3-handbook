"""S1, Chapter 8, fig:bnd-moves-chart. The list of the lab: four things, four moves, empty boxes and the two faces."""

from _s1 import Art, page
from _s1_08 import cloth_tube, face, sheet, sock, sponge

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-lab-moves-chart", size=(FULL, 3.27), kind="drawing",
        alt="A list with four rows and four columns. The rows are a sponge, a towel, a sock and a sheet of paper. The columns are squash, bend, twist and stretch. All boxes are empty, only paper and stretch "
            "has a line. Under the list are two faces: a happy one, it comes back, and a calm one, it stays.")
def chart(c):
    page(c, FULL, 3.27)
    a, x0, w, h, y0 = Art(c), 2.75, 2.66, 1.5, 1.25
    a.shape([(0.05, y0), (13.39, y0), (13.39, 8.2), (0.05, 8.2)], "#FFFFFF", None)
    a.shape([(0.05, 7.25), (13.39, 7.25), (13.39, 8.2), (0.05, 8.2)], "#FBE6D8", None)
    for k in range(6):
        y = (8.2, 7.25, 5.75, 4.25, 2.75, 1.25)[k]
        a.stroke([(0.05, y), (13.39, y)], "#8A7350", 1.1, soft=False)
        x = (0.05, x0, x0 + w, x0 + 2 * w, x0 + 3 * w, 13.39)[k]
        a.stroke([(x, y0), (x, 8.2)], "#8A7350", 1.1, soft=False)
    for k, words in enumerate(("squash", "bend", "twist", "stretch")):
        a.word((x0 + (k + 0.5) * w, 7.7), words)
    sponge(a.sub((1.4, 6.05), 0.75))
    cloth_tube(a.sub((1.4, 5.0), 0.85), [(-1.0, 0), (1.0, 0)], 0.75)
    sock(a.sub((0.55, 3.55), 0.78))
    sheet(a.sub((1.4, 1.4)), 0.95, 1.2)
    a.stroke([(x0 + 3.25 * w, y0 + 0.5 * h), (x0 + 3.75 * w, y0 + 0.5 * h)], "#5B6472", 2.6, soft=False)
    face(a.sub((0.6, 0.55), 0.42))
    a.word((3.35, 0.52), "it comes back")
    face(a.sub((8.0, 0.55), 0.42), False)
    a.word((9.75, 0.52), "it stays")
