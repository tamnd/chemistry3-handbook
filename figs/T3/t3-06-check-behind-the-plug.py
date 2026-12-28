"""T3, Chapter 6, fig:nrj-check-behind-the-plug. Four cards with the way of one megajoule."""

from _t3 import ENERGY, GREY, arrow, box, link, page, words
from _t3_06 import vessel
from chb.figlib import FULL, figure


@figure("t3-06-check-behind-the-plug", size=(FULL, 2.9), kind="drawing",
        alt="Four cards with the letters A to D. In each a flask holds one megajoule. A: fuel, boiler, steam. B: fuel, power "
            "station, microwave oven. C: fuel, power station, wire in the liquid. D: fuel, power station, heat pump, which also "
            "takes heat from outside.")
def views(c):
    page(c, FULL, 2.9)
    for (name, way), x in zip((("A", ("boiler", "steam")), ("B", ("power station", "microwave")), ("C", ("power station", "wire")), ("D", ("power station", "heat pump"))),
                              (1.85, 5.1, 8.35, 11.6), strict=True):
        c.rounded_rect(x - 1.5, 0.35, x + 1.5, 7.0, 0.15, color=GREY, width=1.0)
        c.text((x - 1.2, 6.6), r"\textbf{" + name + "}")
        bs = [box(c, x, y, 2.5, 0.75, [t]) for t, y in zip(("fuel", *way), (5.75, 4.55, 3.35), strict=True)]
        link(c, bs[0], bs[1], width=1.2)
        link(c, bs[1], bs[2], width=1.2)
        arrow(c, [(x, 2.95), (x, 2.15)], "energy")
        vessel(c, x, 0.6, 1.3, 1.45, blade=False)
        words(c, x, 1.05, "1 MJ")
    arrow(c, [(10.45, 2.4), (10.8, 2.95)], "energy")
    words(c, 10.6, 2.2, "outside", colour=ENERGY, size="footnotesize")
