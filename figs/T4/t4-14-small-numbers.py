"""T4, Chapter 14, fig:rtk-small-numbers. What 17 cases can carry, and a ratio whose range is wide, mccord2023."""

from _t4_14 import FULL, LINE, MARK, MASS, WRONG, figure, graph, layer, math, page, words


@figure("t4-14-small-numbers", size=(FULL, 2.4), kind="graph",
        alt="Left, a line from 0 to 30 cases. A dot stands at 17 with a bar from 13 to 21, and another dot at 170 cases divided by ten with a much shorter bar from 15.7 to 18.3. Right, a line for a ratio in steps of ten from 0.1 to 100. The dot stands at 3.36, and its bar goes from 0.1 to 111.8 across the mark at 1 that means no difference.")
def views(c):
    page(c, FULL, 2.4)
    f = graph(c, (0.9, 1.2, 6.2, 4.6), (0, 32), (0, 1), [0, 10, 20, 30], [], "cases")
    for y, v, s, name in ((0.72, 17, math.sqrt(17), "17 cases counted"), (0.25, 17, math.sqrt(170) / 10, "170 cases, then divided by 10")):
        a, b, m = f(v - s, y), f(v + s, y), f(v, y)
        c.segment((a[0], a[1]), (b[0], b[1]), color=MASS, width=3.0)
        c.circle((m[0], m[1]), 0.12, color=MASS, width=1.0, fill="#FFFFFF", layer=MARK)
        words(c, m[0], m[1] + 0.45, name)
    words(c, 3.5, 5.6, "the scatter of a small count")

    def at(v):
        return 9.3 + 1.2 * math.log10(v)

    c.segment((7.8, 1.2), (12.9, 1.2), color="ink", width=1.0)
    for v in (0.1, 1, 10, 100):
        c.segment((at(v), 1.2), (at(v), 1.08), color="ink", width=1.0)
        words(c, at(v), 0.83, f"{v:g}")
    c.segment((at(1), 1.2), (at(1), 4.4), color=LINE, width=1.4, dash="dotted")
    words(c, at(1), 4.7, "no difference", colour=LINE)
    c.segment((at(0.1), 2.8), (at(111.8), 2.8), color=WRONG, width=3.0)
    c.circle((at(3.36), 2.8), 0.12, color=WRONG, width=1.0, fill="#FFFFFF", layer=MARK)
    words(c, at(3.36), 3.3, "3.36", colour=WRONG)
    words(c, at(0.1), 2.35, "0.1", colour=WRONG)
    words(c, at(111.8), 2.35, "111.8", colour=WRONG)
    words(c, 10.3, 5.6, "a ratio with its range")
    words(c, 10.3, 0.35, "times as many cases as elsewhere")
