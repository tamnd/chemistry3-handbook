"""S2, Chapter 5, fig:stm-problem-window. A window that is white inside, with a sun that Mai drew with one finger."""

import math

from _s2 import _s1, INK, Art, drop, ground, oval, page, person, tube
from _s2_steam import window

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-problem-window", size=(FULL, 3.2), kind="drawing",
        alt="A window is white inside. A sun with a round middle and eight lines is drawn on the white, and there the blue sky can be seen through the glass. Mai stands on the floor "
            "beside the window, and her finger is on the last line. Two drops of water run down from the lines.")
def problem_window(c):
    page(c, FULL, 3.2)
    b = (0.05, 0.05, 13.41, 8.08)
    ground(c, *b, floor=1.3)
    w = Art(c, (4.9, 2.7))
    window(w, 2.9, 4.5)
    p = (-0.2, 2.6)
    ray = [((p[0] + 1.05 * math.cos(t), p[1] + 1.05 * math.sin(t)), (p[0] + 1.7 * math.cos(t), p[1] + 1.7 * math.sin(t))) for t in (math.radians(45 * k) for k in range(8))]
    line = oval(p, 0.75, 0.75, n=50)
    w.stroke([*line, *line[:3]], "#8CC3E4", 9.0, soft=False)
    for q in ray:
        w.stroke(q, "#8CC3E4", 9.0, soft=False)
    for x, y in ((p[0] - 0.1, 1.25), (p[0] + 1.25, 1.0)):
        drop(w, (x, y - 0.35), 0.13)
    m = person(c, "mai", (9.75, 0.8), 0.86, left=None, right=(1.15, 2.0), look=(-1.0, 0.0))
    tip = w.T([ray[0][1]])[0]
    q = ((tip[0] - m.at[0]) / m.s, (tip[1] - m.at[1]) / m.s)
    m.shape(tube([(-0.72, 3.62), (-1.7, 3.75), (q[0] + 0.45, q[1] - 0.12)], 0.42, 0.34), _s1.PEOPLE["mai"]["skin"], INK, 1.2)
    m.shape(tube([(-0.72, 3.62), (-1.5, 3.72)], 0.56, 0.5), _s1.PEOPLE["mai"]["top"], INK, 1.2)
    m.shape(tube([(q[0] + 0.45, q[1] - 0.12), q], 0.2, 0.17), _s1.PEOPLE["mai"]["skin"], INK, 1.1)
    m.dot((q[0] + 0.5, q[1] - 0.12), 0.27, _s1.PEOPLE["mai"]["skin"], INK, 1.1)
