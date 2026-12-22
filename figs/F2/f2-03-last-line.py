"""F2, Chapter 3, fig:eha-last-line. What stands between a splash and the eye: four walls and the goggles, or the goggles and nothing else."""

from _f2_03 import GOOD, LIQUID, STEEL, drop, flask, place, way

from chb.figlib import FULL, figure, tint

NAMES = ["left out", "less", "closed in", "rule", "goggles"]


@figure("f2-03-last-line", size=(FULL, 2.6), kind="drawing",
        alt="Two rows. A flask on the left sends five drops to an eye on the right. Above, four walls stand in the way, named left out, less, closed in and rule; four drops end at them "
            "and one ends at the goggles. Below, the four walls are missing and drawn with dashes, and all five drops end at the goggles in front of the eye.")
def last(c):
    c.view(0, 13.4, 0, 6.57)
    xs = [3.0, 5.0, 7.0, 9.0, 11.2]
    for k, y0 in enumerate((3.5, 0.6)):
        flask(c, (1.0, y0 + 0.1), 1.35, 1.75)
        ys = [y0 + 0.3 + 0.44 * j for j in range(5)]
        for j, x in enumerate(xs):
            if j < 4:
                if k == 0:
                    c.polygon([(x, y0), (x + 0.16, y0), (x + 0.16, y0 + 2.4), (x, y0 + 2.4)], fill=tint(GOOD, 0.5), color=GOOD, width=0.9)
                else:
                    c.path([(x, y0), (x + 0.16, y0), (x + 0.16, y0 + 2.4), (x, y0 + 2.4)], closed=True, color="muted", width=0.5, dash="dashed")
        order = [2, 0, 4, 1, 3]
        for n, j in enumerate(order):                     # the drop at height j ends at wall n
            stop = xs[n] if k == 0 else xs[4]
            y = ys[j]
            way(c, [(1.95, y), (stop - 0.12, y)], blocked=n < 4 and k == 0, width=0.9)
            drop(c, (1.95, y), 0.1, angle=90)
        c.path([(xs[4] + 0.05, y0 + 0.1), (xs[4] + 0.05, y0 + 2.3)], color=GOOD, width=3.2)
        eye = (12.35, y0 + 1.2)
        c.circle(eye, 0.66, fill="white", width=1.1)
        c.circle((eye[0] - 0.47, eye[1]), 0.2, fill=tint(STEEL, 0.2), color=None)
        c.path(place([(-0.62, 0.32), (-0.79, 0.0), (-0.62, -0.32)], eye), width=0.9)
    for x, words in zip(xs, NAMES, strict=True):
        c.text((x + 0.08, 6.0), words, pos="above", gap=1, color=GOOD)
    for x in xs[:4]:
        c.text((x + 0.08, 0.55), "missing", pos="below", gap=2, color="muted", size="small")
