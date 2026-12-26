"""A3, Chapter 5, fig:glw-twenty-five. One part of the drink becomes 25 parts, and the light gets through."""

from _a3_05 import BACK, FULL, GLASS, GLOW, IN, absorbance, page, rect, tint, words

from chb.figlib import figure


@figure("a3-05-twenty-five-times", size=(FULL, 3.3), kind="drawing",
        alt="On the left a small blue square, one part of the drink with 65 milligrams in a litre. An arrow leads to a large "
            "square of 25 small squares, one blue and 24 pale. Under each stands a strip for one centimetre of the way of the "
            "light. The left strip fades from violet to nearly white, with 8 percent of the light left. The right strip stays "
            "violet, with 91 percent left.")
def fig(c):
    page(c, FULL, 3.3)
    s = 0.72
    rect(c, 2.0, 4.9, 2.0 + s, 4.9 + s, color=GLOW, fill=GLOW, k=0.4, width=1.2)
    words(c, 2.36, 6.2, "one part of the drink")
    words(c, 2.36, 4.4, "65 mg/L", color=GLOW)
    c.arrow((4.6, 5.3), (6.9, 5.3), color="ink", width=1.4)
    words(c, 5.75, 5.7, "with acid")
    for i in range(5):
        for j in range(5):
            one = (i, j) == (0, 2)
            rect(c, 7.9 + s * i, 4.35 + s * j, 7.9 + s * (i + 1), 4.35 + s * (j + 1), color=GLASS, fill=GLOW, k=0.4 if one else 0.94, width=0.6)
    words(c, 11.8, 6.3, "25 parts:", "2.6 mg/L", pos="right", color=GLOW)
    for x0, mg, left in ((0.5, 65, "8"), (7.9, 2.6, "91")):
        a = absorbance(mg)
        assert f"{100 * 10 ** -a:.0f}" == left
        n, w = 40, 3.6
        for i in range(n):
            k = 10 ** (-a * (i + 0.5) / n)
            u, v = x0 + w * i / n, x0 + w * (i + 1) / n + (0.01 if i < n - 1 else 0)
            c.path([(u, 1.9), (v, 1.9), (v, 2.9), (u, 2.9)], closed=True, color=None, fill=tint(IN, 1 - 0.75 * k), layer=BACK)
        rect(c, x0, 1.9, x0 + w, 2.9, color=GLASS, width=1.2)
        c.arrow((x0, 3.2), (x0 + w, 3.2), color=IN, width=1.0)
        words(c, x0 + w + 0.15, 2.4, f"{left} \\%", pos="right", color=IN)
        words(c, x0 + w / 2, 1.45, "1 cm")
    words(c, 5.4, 0.7, "strips: the light of 350 nm that is left on its way", color="mutedtext")
