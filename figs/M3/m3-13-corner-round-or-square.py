"""M3, Chapter 13. Lines of force round a round window and round a square one with rounded corners."""

import math

from _m3 import BACK, CRACK, MARK, METAL, PULL, arrow, page, rect, says, tint, words
from _m3_13 import rim_stress, window_lines

from chb.figlib import FULL, figure


@figure("m3-13-corner-round-or-square", size=(FULL, 3.5), kind="drawing",
        alt="Two plates with a window in the middle, pulled up and down, with lines of force that go round the window. Beside the "
            "round window the lines crowd at the left and the right side, and the highest stress is 3.0 times that of the plate. "
            "Beside the square window with rounded corners they crowd at the four corners, and the highest stress is 3.9 times that "
            "of the plate. Red points mark these places.")
def views(c):
    page(c, FULL, 3.5)
    import_check = (rim_stress(0), rim_stress(1 / 6))
    assert [round(v, 1) for v in import_check] == [3.0, 3.9]
    for x, e, t, u in ((3.45, 0.0, "round", "3.0 times"), (10.0, 1 / 6, "square, with round corners", "3.9 times")):
        r = 1.05 if e == 0 else 1.05 / (1 - e)
        rect(c, x - 2.9, 1.75, x + 2.9, 7.45, colour=METAL, width=1.0, fill=tint(METAL, 0.85), layer=BACK)
        window_lines(c, x, 4.6, 5.8, 5.7, r, e, n=16)
        words(c, x, 8.35, t)
        for v in (-2, 0, 2):
            arrow(c, x + v, 7.5, x + v, 7.98, colour=PULL, width=1.6)
            arrow(c, x + v, 1.7, x + v, 1.22, colour=PULL, width=1.6)
        if e == 0:
            spots = [(r, 0), (-r, 0)]
        else:
            s = max((4 * ((0.25 + 0.5 / (1 + e) / z**2 - 0.75 * e / z**4) / (1 + 3 * e / z**4)).real, a) for a in (math.pi / 2 * i / 900 for i in range(900)) for z in (complex(math.cos(a), math.sin(a)),))[1]
            u0, v0 = r * (math.cos(s) - e * math.cos(3 * s)), r * (math.sin(s) + e * math.sin(3 * s))
            spots = [(i * u0, j * v0) for i in (-1, 1) for j in (-1, 1)]
        for p in spots:
            c.circle((x + p[0], 4.6 + p[1]), 0.1, fill=CRACK, color=CRACK, width=0.6, layer=MARK)
        words(c, x, 4.6, ["at the points", u], colour=CRACK)
    words(c, 0.55, 0.62, "red: the highest stress, in units of the stress far from the window", pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.2, "computed")
