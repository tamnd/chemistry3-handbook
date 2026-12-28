"""T6, Chapter 6, fig:rwy-no-crossing. The line of the cube of 30 cm never meets the curve, and the gap is smallest near 306 K."""

from _t6 import MADE, page, root, says, tint, words
from _t6_06 import BAR, blue, fast, heats, red, same, takes

from chb.figlib import FULL, figure


@figure("t6-06-no-crossing", size=(FULL, 3.0), kind="graph",
        alt="The red curve lies above the blue line everywhere. The gap between them, shaded, is narrow near 306 kelvins, where it "
            "is 0.7 watts, and then opens wider and wider.")
def views(c):
    page(c, FULL, 3.0)
    at = heats(c, (1.5, 1.6, 9.2, 6.2), ts=(297, 323), tt=(300, 305, 310, 315, 320), top=8, yy=(0, 2, 4, 6, 8))
    k = takes(30)
    same(k, 0.2, 9)
    hi = root(lambda t: fast(t) - 8, 300, 340)
    pts = [at(300 + (hi - 300) * i / 80, fast(300 + (hi - 300) * i / 80)) for i in range(81)]
    c.path([at(300, 0), *pts, at(hi, k * (hi - 300))], closed=True, color=None, width=0, fill=tint(MADE, 0.86), layer=1)
    red(c, at, 297, 323, top=8)
    blue(c, at, k, top=6, right=323)
    t = root(lambda t: fast(t) * BAR / t ** 2 - k, 290, 330)
    same(t, 306.4, 1)
    same(fast(t) - k * (t - 300), 0.7, 1)
    c.path([at(t, k * (t - 300)), at(t, fast(t))], arrow="<->", color="ink", width=1.1)
    words(c, at(t, 0)[0] - 0.9, at(0, 3.0)[1], "narrowest here", pos="center")
    words(c, 9.7, 5.4, ["No meeting.", "The gap says how", "fast it warms."], pos="right", gap=0)
    words(c, 9.7, 3.5, ["It is slowest at", "the narrow place."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, the same mixture in a cube of 30 cm")
