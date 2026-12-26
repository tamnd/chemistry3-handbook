"""O3, Chapter 9, fig:cuh-ratio-with-temperature. One gap at five temperatures, computed."""

from _o3_09 import computed, graph, page, ratio, say

from chb.figlib import FULL, figure

POINTS = ((-78, "33.5"), (-40, "18.9"), (0, "12.3"), (25, "10.0"), (100, "6.3"))
assert all(f"{ratio(5.7, 273.15 + t):.1f}" == w for t, w in POINTS)


@figure("o3-09-ratio-with-temperature", size=(FULL, 2.5), kind="graph",
        alt="A graph. The ratio of the products for one gap of 5.7 kilojoules per mole against temperature. It falls from 33.5 at minus 78 "
            "degrees C over 18.9 at minus 40, 12.3 at 0 and 10.0 at 25 to 6.3 at 100 degrees C.")
def views(c):
    page(c, FULL, 2.5)
    f = graph(c, (1.5, 1.3, 11.6, 5.4), (-90, 110), (0, 40), "temperature, °C", "ratio of the products", (-80, -40, 0, 40, 80), (0, 10, 20, 30, 40))
    f.curve(lambda t: ratio(5.7, 273.15 + t), -88, 108, color="accent", width=1.6)
    for t, w in POINTS:
        p = f(t, ratio(5.7, 273.15 + t))
        computed(c, *p, r=0.09)
        say(c, p[0] + 0.15, p[1] + 0.3, w, pos="right")
    say(c, 7.4, 4.7, "gap 5.7 kJ/mol at all temperatures", pos="right", color="mutedtext")
