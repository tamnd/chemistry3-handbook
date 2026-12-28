"""T4, Chapter 6, Section 6. The heat of one tonne of acid, sorted by its temperature."""

from _t4_06 import BACK, ENERGY, FULL, GREY, figure, page, plot, rect, says, tint, words

H = 3.3
BARS = (("gas of the fire", 924, 420, 1.70), ("behind bed 1", 615, 440, 0.59), ("behind bed 2", 516, 440, 0.26), ("behind bed 3", 459, 430, 0.10), ("behind bed 4", 434, 200, 0.79), ("acid of the towers", 100, 70, 1.90))
assert round(sum(b[3] for b in BARS), 1) == 5.3


@figure("t4-06-heat-by-temperature", size=(FULL, H), kind="graph",
        alt="A graph with six bars. Each bar is as wide as the heat of one cooler in gigajoules for one tonne of acid and reaches from its lowest to its highest temperature. The gas of the fire gives 1.70 between 924 and 420 degrees Celsius. The gases behind beds 1, 2 and 3 give 0.59, 0.26 and 0.10 between 615 and 430 degrees. The gas behind bed 4 gives 0.79 between 434 and 200 degrees. The acid of the towers gives 1.90 between 100 and 70 degrees. A dotted line at 250 degrees marks the water that boils at 40 bar.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.7, 7.2), (0, 5.5), (0, 1000), (0, 1, 2, 3, 4, 5), (0, 200, 400, 600, 800, 1000), "heat of one tonne of acid, GJ", "temperature, °C")
    x = 0
    for k, (name, hot, cold, much) in enumerate(BARS):
        a, b = at(x, cold), at(x + much, hot)
        rect(c, *a, *b, colour=ENERGY, fill=tint(ENERGY, 0.55 if hot > 250 else 0.85))
        if k == 0:
            words(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, [name, f"{much:.2f} GJ"])
        x += much
    words(c, at(2.4, 0)[0], at(0, 640)[1], ["behind beds 1, 2 and 3:", "0.59, 0.26 and 0.10 GJ"], pos="right")
    words(c, at(3.5, 0)[0], at(0, 400)[1], ["behind bed 4:", "0.79 GJ"], pos="right")
    words(c, at(4.39, 0)[0], at(0, 155)[1], "acid of the towers: 1.90 GJ")
    c.segment(at(0, 250), at(5.5, 250), color="#1864AB", dash="dotted", width=1.5, layer=BACK)
    words(c, 12.7, at(0, 250)[1] + 0.27, "water boils at 40 bar", pos="left", colour="#1864AB")
    says(c, 13.3, 7.85, "computed")
