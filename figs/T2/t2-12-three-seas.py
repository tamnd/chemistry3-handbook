"""T2, Chapter 12, fig:mbr-three-seas. The osmotic pressure of sea water at 25 °C against the salt, ideal and with the real factor of the ocean."""

from _t2 import GREY, MARK, WATER, page, says, words
from _t2_01 import graph

from chb.figlib import FULL, figure


@figure("t2-12-three-seas", size=(FULL, 2.9), kind="graph",
        alt="The osmotic pressure against the salt from 0 to 45 grams in a kilogram. A dashed line rises to 37 bar, a solid line a "
            "tenth lower. Three dots lie on the solid line: Baltic Sea at 7 grams and 5.0 bar, ocean at 35 grams and 25.8 bar, Red "
            "Sea at 40 grams and 29.5 bar.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.5, 9.3, 6.3), (0, 45), (0, 40), [0, 7, 20, 35, 40], [0, 10, 20, 30, 40], "salt in g for each kg of sea water", "osmotic pressure in bar")
    def ideal(s):
        return 1.11977 * (s / 35.165) / (1 - s / 1000) * 24.715
    assert [round(ideal(s), 1) for s in (7, 35.165, 40)] == [5.5, 28.7, 32.8] and [round(0.9 * ideal(s), 1) for s in (7, 35.165, 40)] == [5.0, 25.8, 29.5]
    S = [0.45 * i for i in range(101)]
    c.path([g(s, ideal(s)) for s in S], color=GREY, width=1.6, dash="dashed")
    c.path([g(s, 0.9 * ideal(s)) for s in S], color=WATER, width=2.1)
    for s, name, dx, dy in ((7, "Baltic Sea: 5.0", 0.3, -0.25), (35.165, "ocean: 25.8", 0.25, -0.5), (40, "Red Sea: 29.5", 1.3, -0.25)):
        x, y = g(s, 0.9 * ideal(s))
        c.circle((x, y), 0.1, fill=WATER, color=WATER, layer=MARK)
        if s != 40:
            words(c, x + dx, y + dy, name, pos="right", colour=WATER)
    words(c, 9.55, g(0, 29.5)[1], "Red Sea: 29.5", pos="right", colour=WATER)
    c.segment((g(40, 0)[0] + 0.12, g(0, 29.5)[1]), (9.5, g(0, 29.5)[1]), color=GREY, width=0.5)
    words(c, 9.55, g(0, 37)[1], "ideal", pos="right", colour="mutedtext")
    words(c, 9.55, g(0, 33.4)[1], "a tenth lower", pos="right", colour=WATER)
    says(c, 13.2, 0.35, "computed")
