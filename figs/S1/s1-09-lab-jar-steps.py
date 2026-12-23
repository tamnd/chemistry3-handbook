"""S1, Chapter 9, fig:grn-lab-jar-steps. The six steps of the lab. The jars stay closed, and the grandfather is beside Mai."""

import numpy as np
from _s1 import CM, INK, Art, box, ground, lens, oval, page, person, strip, tube
from _s1_09 import arm, block, heap, jar, view

from chb.figlib import FULL, figure

COLOURS = "real"


def pencil(c, tip, to):
    c.path([tip, to], color=INK, width=6.4)
    c.path([tip, to], color="#3E9B5B", width=4.4)


@figure("s1-09-lab-jar-steps", size=(FULL, 3.52), kind="apparatus",
        alt="Six numbered pictures. One: three closed jars with water, salt and sand stand on a table, and the grandfather stands beside it. Two: two "
            "hands tilt the jar of sand a little. Three: a hand draws the top of the sand on paper. Four: the jar stands upright again, and the top of the "
            "sand has a slope. Five: a hand lens over a few grains on dark paper. Six: a hand draws a grain in a ring.")
def lab_jar_steps(c):
    page(c, FULL, 3.52)
    b = strip(c, 3, FULL, 1.76, y0=1.76 * CM) + strip(c, 3, FULL, 1.76, first=4)
    x0, y0, x1, y1 = b[0]                                                            # 1: three closed jars and the grown-up
    person(c, "grandfather", (x0 + 2.75, y0 + 0.35), 0.45, left=(-1.4, 2.6), right=(1.2, 2.4), look=(-0.4, -0.8))
    ground(c, *b[0], floor=y0 + 1.75, wall=None, under="#E9BE8A")
    for k, what in enumerate(("water", "salt", "sand")):
        jar(Art(c, (x0 + 0.85 + 1.3 * k, y0 + 0.35), 0.62), what, seed=k + 1)
    x0, y0, x1, y1 = b[1]                                                            # 2: tilt it a little
    q = Art(c, (x0 + 2.15, y0 + 1.95), 1.15, turn=-24)
    jar(q.sub((0, -1.2)), "sand")
    arm(c, b[1], (x0 - 0.6, y0 + 0.3), q.T((-0.95, -0.35))[0], "mai")
    arm(c, b[1], (x1 + 0.6, y0 + 0.3), q.T((0.95, -0.35))[0], "mai")
    x0, y0, x1, y1 = b[2]                                                            # 3: draw the top
    a = Art(c)
    a.shape(box(x0 + 0.7, y0 + 0.35, x0 + 3.4, y0 + 3.2, 0.05), "#FFFFFF", "#5B6472", 1.2)
    q = Art(c, (x0 + 1.95, y0 + 1.75), 0.85, turn=-24)
    q.shape(box(-0.85, -1.2, 0.85, 0.8, 0.15), "#FFFFFF", INK, 1.6)
    q.shape(box(-0.92, 0.8, 0.92, 1.15, 0.06), "#FFFFFF", INK, 1.6)
    q.stroke([(-0.85, -0.42), (0.3, -0.42)], "#3E9B5B", 3.0, soft=False)
    t = q.T((0.3, -0.42))[0]
    pencil(c, t, t + (0.85, 0.75))
    arm(c, b[2], (x1 + 0.7, y0 + 0.3), t + (0.72, 0.5), "mai")
    x0, y0, x1, y1 = b[3]                                                            # 4: it stands again, and the slope stays
    ground(c, *b[3], floor=y0 + 1.2, wall=None, under="#E9BE8A")
    jar(Art(c, (x0 + 1.25, y0 + 0.55), 1.0), "water")
    jar(Art(c, (x0 + 3.15, y0 + 0.55), 1.0), "sand", slope=-30)
    x0, y0, x1, y1 = b[4]                                                            # 5: the lens
    Art(c).shape(box(x0 + 0.5, y0 + 0.3, x1 - 0.5, y0 + 1.7, 0.05), "#4A4F5C", INK, 1.0)
    heap(Art(c, (x0 + 1.05, y0 + 0.55)), "sugar", 0.36)
    p = (x0 + 2.0, y0 + 2.2)
    view(c, p, 1.05, "salt", 6, 0.58, seed=3)
    lens(c, p, 1.05, handle=-28)
    arm(c, b[4], (x1 + 0.7, y0 + 0.2), np.array(p) + 1.9 * np.array((np.cos(np.radians(-28)), np.sin(np.radians(-28)))), "mai")
    x0, y0, x1, y1 = b[5]                                                            # 6: draw one grain
    a.shape(box(x0 + 0.7, y0 + 0.35, x0 + 3.4, y0 + 3.2, 0.05), "#FFFFFF", "#5B6472", 1.2)
    c.path(oval((x0 + 2.0, y0 + 1.85), 1.0, 1.0, n=60), closed=True, color=INK, width=2.0)
    block(Art(c), (x0 + 1.95, y0 + 1.9), (0.72, 0.72, 0.72), 40, line="#3E9B5B")
    t = np.array((x0 + 2.35, y0 + 1.72))
    pencil(c, t, t + (0.85, 0.75))
    arm(c, b[5], (x1 + 0.7, y0 + 0.3), t + (0.72, 0.5), "mai")
