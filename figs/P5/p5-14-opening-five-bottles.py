"""P5, Chapter 14, fig:unk-opening. Five strips under the letters A to E, four traced and one flat."""

from _p5_14 import FULL, RED, figure, page, say, says, strip

H = 3.55


@figure("p5-14-opening-five-bottles", size=(FULL, H), kind="graph",
        alt="Five strips under each other. A has two hills of teeth with a hole near 2143. B has groups of teeth and two deep places near 931 and 966. C has one deep place near 668 with fine teeth on both sides. D has a deep place near 1306 and groups of teeth. E is a flat line from 600 to 4000.")
def draw(c):
    page(c, FULL, H)
    rows = (("A", "co", 2050, 2230, range(2060, 2221, 40)), ("B", "nh3", 838, 1212, range(850, 1201, 50)),
            ("C", "co2", 633.5, 703.5, range(640, 701, 10)), ("D", "ch4", 1210, 1406, range(1220, 1401, 40)))
    for k, (name, gas, low, high, ticks) in enumerate(rows):
        strip(c, gas, 7.75 - 1.72 * k, 1.05, low, high, ticks, name)
    x = strip(c, "", 0.87, 1.05, 600, 4000, range(1000, 4000, 1000), "E", trace=[])
    c.segment((x(600), 1.8), (x(4000), 1.8), width=0.9)
    say(c, x(2300), 1.4, "no line at all", pos="center", color=RED)
    says(c, 13.3, 0.12, "measured, A to D; E is drawn")
    say(c, 0.1, 0.12, "wavenumber, cm⁻¹", color="mutedtext")
