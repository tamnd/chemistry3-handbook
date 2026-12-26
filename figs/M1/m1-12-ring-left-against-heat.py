"""M1, Chapter 12, fig:rop-ring-left. The ring in balance with its chains against the temperature, for two lactones."""

from _m1_12 import FULL, GREY, ONE, TWO, W, data, drops, figure, graph, math, page, says, stays, words


@figure("m1-12-ring-left-against-heat", size=(FULL, 2.7), kind="graph",
        alt="The ring that is left, in moles for each litre on a logarithmic scale from 0.01 to 100, against the temperature from minus 150 to 200 degrees Celsius. The line of delta-valerolactone rises and meets 1 mole for each litre at 153 degrees. The line of gamma-butyrolactone lies higher and is flatter and meets it at minus 137 degrees.")
def f(c):
    page(c, FULL, 2.7)
    x0, y0, x1, y1 = 1.3, 1.35, W - 0.25, 6.1
    p = graph(c, (-160, 200), (-2, 2), (x0, y0, x1, y1), (-150, -100, -50, 0, 50, 100, 150, 200), (-2, -1, 0, 1, 2), "temperature, °C", "ring that is left, mol/L", yl=("0.01", "0.1", "1", "10", "100"))
    drops(c, p(-160, 0), p(200, 0), "ink")
    for name, colour in (("delta-valerolactone", ONE), ("gamma-butyrolactone", TWO)):
        heat, entropy, _ = data()[name]
        points = [(t, math.log10(stays(t, heat, entropy))) for t in range(-160, 201, 2)]
        c.path([p(t, y) for t, y in points if -2 <= y <= 2], color=colour, width=1.8)
        meets = heat * 1000 / entropy - 273.15
        assert round(meets) in (153, -137), meets
        c.circle(p(meets, 0), 0.09, fill="white", color=colour, width=1.4)
        words(c, *(p(meets - 3, 0.24) if meets > 0 else p(meets + 8, -0.24)), f"{meets:.0f} °C".replace("-", "−"), colour, "left" if meets > 0 else "right")
    words(c, *p(-35, -1.6), "δ-valerolactone", ONE, "right")
    words(c, *p(-15, 1.4), "γ-butyrolactone", TWO, "right")
    says(c, W - 0.25, y1 + 0.3, "computed")
    assert GREY
