"""E1, Chapter 10, fig:glu-cup-in-hot-tea. Two cups with tea of 80 degrees Celsius."""

from _e1_10 import arc, area, page, smooth, thermometer, words

from chb.figlib import FULL, MAIN, figure

TEA = "#B7791F"


def cup(c, x, y, bent):
    """A cup without a handle with its foot at (x, y). A bent cup leans to the right and has a lower rim there."""
    s = 1.0 if bent else 0.0
    left = [(x - 0.62 + s * a, y + b) for a, b in ((0.0, 0.0), (-0.12, 0.6), (-0.02, 1.2), (0.25, 1.7), (0.55, 2.05))]
    right = [(x + 0.62 + s * a, y + b) for a, b in ((0.0, 0.0), (0.28, 0.45), (0.42, 0.85), (0.75, 1.15), (1.15, 1.35))]
    if not bent:
        left = [(x - 0.62 - 0.33 * k / 4, y + 0.56 * k) for k in range(5)]
        right = [(x + 0.62 + 0.33 * k / 4, y + 0.56 * k) for k in range(5)]
    tea = [*left[:4], *right[:4][::-1]]
    if bent:
        left, right = smooth(left), smooth(right)
        tea = [*left[:13], *right[:19][::-1]]
        c.path(smooth([left[-1], ((left[-1][0] + right[-1][0]) / 2, right[-1][1] + 0.15), right[-1]]), color="ink", width=1.0)
    area(c, tea, TEA)
    c.path([*left[::-1], *right], color="ink", width=1.5, layer=MAIN)
    if not bent:
        c.path(arc((x, y + 2.24), 0.95, 0.13), closed=True, color="ink", width=1.0)
    return y + 2.2


@figure("e1-10-cup-in-hot-tea", size=(FULL, 2.6), kind="drawing",
        alt="Two cups with brown tea, each beside a thermometer from 0 to 180 degrees that shows 80. Left, polypropylene: the cup stands straight, and the mark on its thermometer is at 163, above the "
            "tea. Right, polylactic acid: the cup leans over and its rim has sunk at one side, and the mark is at 62, below the tea.")
def tea(c):
    page(c, FULL, 2.6)
    for x, name, point, bent, why in ((0.3, "polypropylene, PP (5)", 163, False, "crystals melt"), (7.2, "polylactic acid, PLA (7)", 62, True, "tangle gets soft")):
        cup(c, x + 1.3, 1.6, bent)
        c.segment((x, 1.6), (x + 3.0, 1.6), color="muted", width=1.2)
        at = thermometer(c, x + 3.75, 1.45, 5.5, 80, 0, 180)
        for v, t in ((80, "tea, 80 °C"), (point, f"{why}, {point} °C")):
            y = at(v) + (0.12 if v == 80 and bent else -0.12 if v == 62 else 0)
            mark = v == point
            c.segment((x + 3.92, at(v)), (x + 4.12, y), color="#1D4ED8" if mark else "#B91C1C", width=2.0 if mark else 1.1)
            lines = [t.split(",")[0] + ",", t.split(", ")[1]] if mark else t
            words(c, x + 4.2, y - (0.12 if v == 62 else 0), lines, pos="right", gap=0) if not mark else [words(c, x + 4.2, y + d, s, pos="right", gap=0) for d, s in zip((0.0, -0.42), lines, strict=True)]
        words(c, x + 3.0, 0.65, name)
