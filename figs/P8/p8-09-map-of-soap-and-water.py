"""P8, Chapter 9: the map of sodium dodecyl sulfate and water, with the walk at 70 °C."""

from _p8_09 import FULL, HEAD, figure, lands, page, plot, rect, says, words


@figure("p8-09-map-of-soap-and-water", size=(FULL, 3.55), kind="graph",
        alt="A map with the share of soap from 0 to 100 percent to the right and the temperature from 0 to 100 °C upwards. On the left is a clear "
            "liquid, in the middle rods, on the right sheets in the warm part. Solid crystals fill the lower part and the far right. "
            "A dashed line at 70 °C goes through clear liquid, rods, a narrow land, sheets, and crystals.")
def the_map(c):
    page(c, FULL, 3.55)
    at = plot(c, (1.2, 1.5, 12.7, 7.85), (0, 100), (0, 100), (0, 20, 40, 60, 80, 100), (0, 20, 40, 60, 80, 100), "sodium dodecyl sulfate, \\% by mass", "temperature, °C")
    lands(c, at, "SDS", 0, 100)
    rect(c, 1.2, 1.5, 12.7, 7.85, "ink", 0.8)
    c.path([at(0, 70), at(100, 70)], color=HEAD, width=1.8, dash="dashed")
    words(c, *at(19, 50), ["clear liquid:", "single molecules,", "then balls"])
    words(c, *at(52, 58), ["rods in a", "honeycomb"])
    words(c, *at(81.5, 81), ["sheets in", "a stack"])
    words(c, *at(55, 13), "solid crystals beside a liquid or a liquid crystal")
    c.path([at(43.2, 95.5), at(40.6, 95.5)], arrow="->", width=0.9)
    c.path([at(60.8, 95.5), at(65.5, 95.5)], arrow="->", width=0.9)
    words(c, *at(52, 95.5), "states between")
    words(c, *at(12, 74), "our walk, 70 °C", colour=HEAD)
    words(c, *at(88.5, 28), "crystals", pos="left")
    c.path([at(88.7, 28), at(94, 28)], arrow="->", width=0.9)
    says(c, 13.3, 0.25, "measured borders, read by a program from a printed diagram")
