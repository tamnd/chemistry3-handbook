"""T4, Chapter 5: the share of NO2 at equilibrium"""

from _t4_05 import arrow, BACK, BROWN, brown, curve, ENERGY, figure, FULL, GREY, mark, page, plot, rect, says, tint, words

H = 2.7


@figure("t4-05-no-likes-the-cold", size=(FULL, H), kind="graph", aspect="auto",
        alt="The share of nitrogen monoxide that can be nitrogen dioxide against the temperature. At 1 bar it is 97 percent at 200 degrees, 79 at 300, 45 at 400, 19 at 506 and 1 percent at 900 degrees. At 8 bar the curve lies further to the right.")
def f(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.7, 12.6, 5.85), (0, 900), (0, 100), range(0, 901, 100), (0, 25, 50, 75, 100), "temperature, °C", "share of the NO that can be brown gas, percent")
    rect(c, *at(0, 0), *at(900, 100), colour=None, width=0, fill=tint(BROWN, 0.94), layer=BACK)
    curve(c, at, lambda t: 100 * brown(t, 8), 40, 900, GREY, 1.6, dash="dashed", n=120)
    curve(c, at, lambda t: 100 * brown(t), 40, 900, BROWN, 2.3, n=120)
    for t in (200, 506):
        mark(c, *at(t, 100 * brown(t)))
    words(c, *at(170, 86), r"200 °C: 97 \%", pos="left")
    words(c, *at(490, 12), r"506 °C: 19 \%", pos="left")
    words(c, *at(325, 60), "1 bar", pos="left", colour=BROWN)
    words(c, *at(455, 60), "8 bar", pos="right", colour=GREY)
    arrow(c, [at(880, 38), at(690, 38)], "energy")
    words(c, *at(785, 50), ["cool it"], colour=ENERGY)
    says(c, 13.3, 0.3, "computed with the gas behind the net")
