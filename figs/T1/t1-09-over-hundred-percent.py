"""T1, Chapter 9, Section 2. The heat that a boiler gives, held against two rulers."""

from _t1_09 import ENERGY, FULL, SMOKE, WATER, figure, page, rect, scale, tint, words

H = 2.1


@figure("t1-09-over-hundred-percent", size=(FULL, H), kind="drawing",
        alt="A bar for 105 kilowatt hours of heat from the boiler. Above it lies a ruler for the lower heating value, 100 kilowatt hours, and it is shorter than the bar: 105 percent. Below it lies a ruler for the higher heating value of the same gas, 111 kilowatt hours, and it is longer than the bar: 95 percent.")
def way(c):
    page(c, FULL, H)
    x = scale(0.4, 10.4, 0, 111)
    rect(c, x(0), 2.25, x(105), 3.05, colour=ENERGY, width=1.0, fill=tint(ENERGY, 0.5))
    words(c, x(52), 2.65, "105 kWh for the house")
    for y, end, name, share, colour in ((3.75, 100, "lower value of the gas: 100 kWh", "105 %", SMOKE), (0.95, 111, "higher value of the same gas: 111 kWh", "95 %", WATER)):
        rect(c, x(0), y, x(end), y + 0.6, colour=colour, width=1.1, fill=tint(colour, 0.88))
        for v in range(0, end + 1, 10):
            c.segment((x(v), y + 0.6), (x(v), y + 0.47), color=colour, width=0.8)
        words(c, x(50), y + 0.18, name, colour=colour)
        words(c, 12.1, y + 0.3, share.replace("%", "percent"), size="large", colour=colour)
    c.segment((x(105), 0.7), (x(105), 4.7), color=ENERGY, width=0.9, dash="dashed")
