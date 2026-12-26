"""O3, Chapter 3: lab count the teeth."""

from _o3_03 import distances, tower
from _o3_03_draw import FULL, page, axes, BACK, EMPTY_INK, FULL_INK, np, words, figure


@figure("o3-03-lab-count-the-teeth", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="An empty page for results over the angle from 0 to 60 degrees, with the shortest distance in percent of the "
            "distance in the gaps from 84 to 102. Two lines are drawn: the tower of the text rises from 88.6 to 100, ethane "
            "from 91.5 to 100.")
def lab_count_the_teeth(c):
    page(c, FULL, 2.7)
    at = axes(c, (1.6, 12.9, 1.15, 6.1), (0, 60), (84, 102), [0, 10, 20, 30, 40, 50, 60], [84, 88, 92, 96, 100], "angle, degrees", "shortest distance, in percent of the gap value")
    for u in range(0, 61, 10):
        c.segment(at(u, 84), at(u, 102), color="light", width=0.5, layer=BACK)
    for v in range(84, 103, 2):
        c.segment(at(0, v), at(60, v), color="light", width=0.5, layer=BACK)
    t = np.linspace(0, 60, 61)
    c.path([at(u, 100 * tower(u) / tower(60)) for u in t], color=EMPTY_INK, width=1.6)
    c.path([at(u, 100 * distances(u)[0] / distances(60)[0]) for u in t], color=FULL_INK, width=1.4, dash="dashed")
    words(c, at(23, 0)[0], at(0, 89.2)[1], "tower of the text", EMPTY_INK, pos="right")
    words(c, at(3, 0)[0], at(0, 93.6)[1], "ethane", FULL_INK, pos="right")
