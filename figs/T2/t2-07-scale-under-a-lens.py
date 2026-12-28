"""T2, Chapter 7, fig:hxr-scale-under-a-lens. A steel wall with a layer of lime scale, and the two resistances as bars."""

import math

from _t2_07 import BACK, COLD, CONDUCTIVITY, FILL, FULL, GREY, MARK, STEEL, STILL, figure, page, rect, says, tint, words


@figure("t2-07-scale-under-a-lens", size=(FULL, 3.0), kind="drawing",
        alt="Left: a round view of a steel wall of 1 millimetre with a rough layer of scale of half a millimetre and water beside it. Right: two bars. The steel holds back 0.063, "
            "the scale 0.227 square metres and kelvin for each kilowatt.")
def views(c):
    page(c, FULL, 3.0)
    x, y, r = 3.4, 3.9, 2.8
    at = lambda d: (x + r * math.cos(math.radians(d)), y + r * math.sin(math.radians(d)))         # noqa: E731
    cut = lambda u: math.degrees(math.acos(u / r))                  # noqa: E731
    disc = [at(d) for d in range(0, 360, 3)]
    c.polygon(disc, fill=tint(COLD, 0.85), color=None, width=0, layer=BACK)
    a = cut(0.6)
    c.polygon([at(a + (360 - 2 * a) * i / 60) for i in range(61)], fill=tint(STEEL, 0.5), color=None, width=0, layer=FILL)
    ragged = [(x + 1.65 + 0.16 * math.sin(2.3 * k) + 0.09 * math.sin(5.1 * k), y - 2.2 + 4.4 * k / 24) for k in range(25)]
    c.polygon([(x + 0.6, y - 2.72), (x + 1.5, y - 2.34), *ragged, (x + 1.5, y + 2.34), (x + 0.6, y + 2.72)], fill=tint(STILL, 0.7), color=STILL, width=0.9, layer=FILL)
    for k in range(26):
        c.circle((x + 0.78 + 0.62 * ((k * 0.618) % 1), y - 2.1 + 4.2 * (k + 0.5) / 26), 0.05, fill=tint(COLD, 0.6), color=COLD, width=0.4, layer=MARK)
    c.path([*disc, disc[0]], color=GREY, width=2.6, layer=MARK)
    words(c, x - 1.1, y, ["steel", "1 mm"])
    words(c, 7.0, 6.3, ["scale, 0.5 mm,", "with water in its pores"], pos="right", colour=STILL)
    c.segment((6.9, 6.3), (4.6, 5.2), color=GREY, width=0.6)
    words(c, 7.0, 4.75, "resistance in m² K/kW", pos="right")
    for i, (name, v, ink) in enumerate((("steel", 0.001 / 16, STEEL), ("scale", 0.0005 / CONDUCTIVITY["lime scale"], STILL))):
        b = 3.7 - 0.95 * i
        rect(c, 8.2, b - 0.26, 8.2 + 16500 * v, b + 0.26, colour=ink, fill=ink, k=0.6, width=0.8)
        words(c, 8.05, b, name, pos="left")
        words(c, 8.3 + 16500 * v, b, f"{1000 * v + 1e-9:.3f}", pos="right")
    says(c, 13.2, 0.25, "computed")
