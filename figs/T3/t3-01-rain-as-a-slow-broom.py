"""T3, Chapter 1, fig:www-rain-as-a-slow-broom. A thousand squares of one tonne on a hectare, and the part of one square that a year of rain
takes."""

from _t3 import GONE, GREY, MARK, WATER, page, square, words
from _t3_01 import EARTH, cloud, rain, rect
from chb.figlib import FULL, figure


@figure("t3-01-rain-as-a-slow-broom", size=(FULL, 2.8), kind="drawing",
        alt="A field with a thousand small ochre squares in 20 rows of 50, each one tonne. A cloud rains on it. On the right one "
            "square is drawn large, and a thin blue strip at its edge, one hundredth of its width, is what the rain of one year "
            "takes: 10 kg.")
def views(c):
    page(c, FULL, 2.8)
    a = 0.155
    for i in range(1000):
        x, y = 0.4 + (i % 50) * a, 1.15 + (i // 50) * a
        square(c, x, y, a * 0.86, GONE)
    c.segment((0.3, 1.08), (8.25, 1.08), color=EARTH, width=1.6)
    cloud(c, 2.6, 6.35, 1.3)
    cloud(c, 5.6, 6.4, 1.4)
    rain(c, 1.6, 6.8, 4.5, 5.75, 22)
    words(c, 4.3, 0.6, "one hectare, 1000 squares of 1 t")
    rect(c, 9.7, 2.0, 12.7, 5.0, GONE, GONE, 0.55, 1.2)
    rect(c, 9.7, 2.0, 9.73, 5.0, WATER, WATER, 0.0, 1.0, layer=MARK)
    for p in ((9.7, 5.0), (9.7, 2.0)):
        c.segment((8.1, 4.0), p, color=GREY, width=0.6, dash="dashed")
    words(c, 11.2, 3.5, "one square, 1 t")
    words(c, 11.2, 1.4, ["one year of rain takes", "this strip: 10 kg"], colour=WATER)
    words(c, 11.2, 5.4, "drawn larger", colour=GREY)
