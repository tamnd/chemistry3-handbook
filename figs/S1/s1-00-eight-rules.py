"""S1, Front matter, fig:s1-eight-rules. The eight rules of the labs, one picture for each."""

import numpy as np
from _s1 import INK, WATER, WATER_EDGE, Art, bowl, box, drop, number, oval, person, spline, spoon, steam, table, thing, tube
from _s1_00 import NO, YES, cross, glazed_cup, grid, tick
from _s1_08 import sponge
from _s1_09 import heap

from chb.figlib import FULL, figure

COLOURS = "real"


def flame(a):
    """A candle that burns."""
    a.shape(box(-0.28, 0.0, 0.28, 1.0, 0.06), "#FBF4E6", INK, 1.1)
    a.stroke([(0, 1.0), (0, 1.2)], INK, 1.6, soft=False)
    a.shape(spline([(0, 1.12), (0.26, 1.42), (0.0, 2.05), (-0.26, 1.42)]), "#FF9A2E", "#C2562E", 1.1)
    a.shape(spline([(0, 1.18), (0.12, 1.38), (0.0, 1.68), (-0.12, 1.38)]), "#FFE27A", None)


def plug(a):
    """A plug with its cord."""
    a.stroke([(0, 0.0), (0.1, -0.35), (0.5, -0.5), (0.95, -0.3)], INK, 3.0)
    a.shape(box(-0.36, 0.0, 0.36, 0.75, 0.14), "#F4F6F9", INK, 1.2)
    for x in (-0.17, 0.17):
        a.shape(box(x - 0.05, 0.75, x + 0.05, 1.12, 0.02), "#BFC8D2", "#46505C", 1.0)


def tap(a):
    """A tap from the left with a jet of cold water."""
    a.shape(tube([(-1.6, 1.0), (-0.1, 1.0), (0.18, 0.92), (0.22, 0.62)], 0.34, soft=True), "#BFC8D2", "#46505C", 1.2)
    a.shape(tube([(-0.9, 1.1), (-0.9, 1.55)], 0.2), "#BFC8D2", "#46505C", 1.2)
    a.shape(oval((-0.9, 1.62), 0.42, 0.13), "#3F78B5", INK, 1.1)
    a.shape(tube([(0.22, 0.6), (0.22, -1.7)], 0.22, 0.28), WATER, WATER_EDGE, 1.0)


@figure("s1-00-eight-rules", size=(FULL, 3.5), kind="drawing",
        alt="Eight numbered cards. Four have a green tick: 1, Grandfather stands beside Mai. 2, Sam asks with a question mark over his head before he touches a sponge. 3, a bowl of "
            "water stands on a table, and Mai stands on the floor beside it. 8, two hands under a tap. Four have a red cross: 4, a spoon with salt near a mouth. 5, a candle, a "
            "steaming cup and a plug. 6, a drinking glass and a pottery cup. 7, a plastic bag that lies flat.")
def eight_rules(c):
    good = (1, 2, 3, 8)
    for k, ((x0, y0, x1, y1), _) in enumerate(grid(c, 8, 4, 3.5, fills=[YES if n + 1 in good else NO for n in range(8)])):
        n, x, y, a = k + 1, (x0 + x1) / 2, y0 + 0.25, Art(c)
        if n == 1:
            person(c, "grandfather", (x + 0.62, y), 0.4, look=(-1, -0.8))
            person(c, "mai", (x - 0.85, y), 0.4, look=(1, 0.5))
        elif n == 2:
            person(c, "sam", (x - 0.65, y), 0.45, look=(1, 0))
            table(c, x + 0.05, x1 - 0.1, y + 1.4, 0.35, leg=y)
            sponge(Art(c, (x + 0.8, y + 1.2), 0.36))
            a.shape(oval((x + 0.75, y + 3.0), 0.48, 0.46), "#FFFFFF", INK, 1.2)
            a.word((x + 0.75, y + 2.98), "?", size="Large")
        elif n == 3:
            person(c, "mai", (x - 0.85, y), 0.45, look=(1, -0.6))
            table(c, x - 0.15, x1 - 0.05, y + 1.4, 0.4, leg=y)
            bowl(Art(c, (x + 0.72, y + 1.15), 0.48), 0.6)
        elif n == 4:
            m = Art(c, (x - 0.35, y - 1.3), 0.82)
            head = m
            head.shape(oval((-0.1, 3.6), 1.05, 0.98), "#F4CFA6")
            head.shape(oval((-1.12, 3.5), 0.2, 0.2), "#F4CFA6", INK, 1.1)
            for ex in (-0.35, 0.45):
                head.shape(oval((ex, 3.7), 0.1, 0.13), INK, None)
                head.stroke([(ex - 0.15, 4.02), (ex, 4.08), (ex + 0.15, 4.02)], INK, 1.3)
            head.shape(oval((0.08, 3.06), 0.17, 0.15), "#8F2F2A", INK, 1.0)
            s = Art(c, (x + 1.4, y + 0.35), 0.5, turn=62)
            spoon(s, "plastic")
            q = s.T((0, 3.25))[0]
            heap(Art(c, (q[0], q[1] - 0.02), 0.3), "salt", 0.9)
        elif n == 5:
            flame(Art(c, (x - 1.0, y + 0.2), 1.0))
            glazed_cup(Art(c, (x + 0.02, y + 0.2), 0.62), "pottery")
            steam(Art(c, (x + 0.02, y + 1.3), 0.8), (0, 0))
            plug(Art(c, (x + 0.95, y + 0.85), 0.8))
        elif n == 6:
            thing(Art(c, (x - 0.75, y + 0.4), 1.15), "glass", "glass")
            glazed_cup(Art(c, (x + 0.6, y + 0.4), 0.95), "pottery")
        elif n == 7:
            table(c, x0 + 0.2, x1 - 0.2, y + 2.1, 1.5, leg=y)
            b = Art(c, (x, y + 1.3), 1.0)
            b.shape(np.array([(-0.95, -0.55), (0.95, -0.55), (0.72, 0.42), (0.42, 0.42), (0.38, 0.68), (0.2, 0.68), (0.2, 0.42), (-0.2, 0.42), (-0.2, 0.68), (-0.38, 0.68), (-0.42, 0.42), (-0.72, 0.42)]),
                    "#E9F3FA", "#5B7C93", 1.5)
            for p, q in (((-0.55, -0.3), (-0.4, 0.2)), ((0.1, -0.4), (0.2, 0.1)), ((0.5, -0.2), (0.4, 0.25))):
                b.stroke([p, q], "#9BB9CB", 1.3, soft=False)
        else:
            tap(Art(c, (x + 0.05, y + 2.1), 0.95))
            w = Art(c, (x + 0.26, y + 1.1), 1.0)
            for d in (-1, 1):
                f = w.sub(flip=d > 0)
                f.shape(tube([(-1.35, -0.55), (-0.7, -0.15)], 0.62, 0.45, soft=False), "#E4483C", INK, 1.1)
                f.shape(tube([(-0.72, -0.17), (-0.05, 0.12)], 0.42, 0.4, soft=False), "#F4CFA6", INK, 1.1)
                f.stroke([(-0.42, 0.2), (-0.1, 0.3)], INK, 0.9, soft=False)
            for p in ((-0.35, -0.55), (0.4, -0.6), (-0.1, -0.85), (0.2, -0.95)):
                drop(w, p, 0.09)
        number(c, (x0 + 0.5, y1 - 0.5), n)
        (tick if n in good else cross)(Art(c, (x1 - 0.5, y1 - 0.5), 0.6))
