"""S2, Chapter 2, fig:thw-four-places. Four equal blocks after four hours in four places. The moving figure is interactive/four-places."""

from _s2 import CM, INK, TABLE, TABLE_EDGE, Art, box, number, page, strip, the_sun, thing
from _s2_02 import cellar_wall, left_after, plate
from _s2_ice import block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-four-places", size=(FULL, 2.6), kind="drawing",
        alt=("Four pictures of the same time. One: on the board of a sunny window stands a plate with only a puddle. Two: on a table in a "
             "room stands a plate with only a puddle. Three: in a cellar with stone walls a plate holds a small round block in a puddle. "
             "Four: in a refrigerator a plate holds a larger block in a puddle."))
def four_places(c):
    page(c, FULL, 2.6)
    boxes = strip(c, 4, FULL, 2.6, top=2.0)
    for n, (b, place) in enumerate(zip(boxes, ("window", "table", "cellar", "refrigerator"), strict=True), 1):
        a, x, y = Art(c), (b[0] + b[2]) / 2, b[1]
        if place == "window":
            a.shape(box(b[0] + 0.35, y + 2.35, b[2] - 0.35, b[3] - 0.85, 0.06), "#C98B4E", "#7A4B22", 1.3)
            a.shape(box(b[0] + 0.5, y + 2.5, b[2] - 0.5, b[3] - 1.0, 0.04), "#D3EDF9", "#7A4B22", 1.0)
            the_sun(Art(c, (x + 0.52, y + 4.52), 0.46))
            for q in ([(x, y + 2.5), (x, b[3] - 1.0)], [(b[0] + 0.5, y + 3.7), (b[2] - 0.5, y + 3.7)]):
                a.stroke(q, "#7A4B22", 1.8, soft=False)
        elif place == "table":
            a.shape(box(x - 0.95, y + 3.0, x + 0.95, y + 4.5, 0.05), "#FFFFFF", "#7A4B22", 1.6)
            a.shape([(x - 0.8, y + 3.15), (x + 0.8, y + 3.15), (x + 0.8, y + 3.6), (x + 0.2, y + 3.9), (x - 0.2, y + 3.55), (x - 0.8, y + 3.8)], "#8CC27A", None)
            a.dot((x + 0.4, y + 4.15), 0.16, "#FFD447", "#E8A317", 1.0)
        elif place == "cellar":
            cellar_wall(a, b, y + 2.0)
            a.shape(box(b[0] + 0.02, y + 1.85, b[2] - 0.02, y + 2.05, 0.02), "#A9754A", "#7A4B22", 1.0)
            thing(Art(c, (b[0] + 0.62, y + 2.05), 0.6), "bottle", "glass")
            thing(Art(c, (b[2] - 0.75, y + 2.05), 0.62), "jar", "pottery")
        else:
            a.shape(box(*b, 0.3), "#EAF3F8", None)
            a.shape(box(b[0] + 0.12, b[1] + 0.12, b[2] - 0.12, b[3] - 0.12, 0.22), "#F8FCFE", "#9FB3C2", 1.4)
            a.stroke([(b[0] + 0.12, y + 3.4), (b[2] - 0.12, y + 3.4)], "#8FA3B3", 2.4, soft=False)
            a.shape([(b[0] + 0.45, y + 1.75), (b[2] - 0.45, y + 1.75), (b[2] - 0.12, y + 0.4), (b[0] + 0.12, y + 0.4)], "#DCE9F1", "#8FA3B3", 1.4)
            thing(Art(c, (b[0] + 0.85, y + 3.45), 0.62), "bottle", "plastic")
            thing(Art(c, (b[2] - 1.05, y + 3.45), 0.62), "jar", "pottery")
        c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=2)
        number(c, (b[0] + 0.5, b[3] - 0.5), n)
        plate(Art(c, (x, y + 0.95)), 1.42)
        block(Art(c, (x - 0.06, y + 0.8), 0.64), left_after(place, 4))
