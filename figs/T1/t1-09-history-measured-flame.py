"""T1, Chapter 9, Section 4. Four measured temperatures of the flame of a Bunsen burner, and the pair of wires of the thermometer. The numbers are those of refs/britannica1911flame."""

from _t1_09 import ENERGY, FULL, GREY, METAL, SMOKE, WATER, dot, figure, page, plot, rect, tint, words

H = 2.5


@figure("t1-09-history-measured-flame", size=(FULL, H), kind="story",
        alt="On the left a flame of a burner with two thin wires that meet inside it, one of platinum and one of platinum with a tenth of rhodium, and they lead to a meter for the voltage. On the right a line of years with four measured temperatures: 1770 degrees Celsius in 1896, 1830 in 1899, 1780 in 1902 and 1871 in 1905.")
def way(c):
    page(c, FULL, H)
    rect(c, 1.55, 0.3, 2.05, 2.2, width=1.1, fill=tint(METAL, 0.4))
    rect(c, 1.1, 0.15, 2.5, 0.4, width=1.1, fill=tint(METAL, 0.3))
    c.path([(1.6, 2.22), (1.2, 2.9), (1.45, 3.8), (1.8, 4.75), (2.15, 3.8), (2.4, 2.9), (2.0, 2.22)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.72))
    c.path([(1.68, 2.22), (1.8, 3.2), (1.92, 2.22)], closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.4))
    c.path([(1.8, 3.7), (3.3, 4.0), (4.9, 4.0), (4.9, 2.4)], color=SMOKE, width=1.3)
    c.path([(1.8, 3.7), (3.3, 3.4), (4.2, 3.4), (4.2, 2.4)], color="ink", width=1.3)
    dot(c, (1.8, 3.7), ENERGY, 0.1)
    c.circle((4.55, 1.75), 0.68, width=1.2, fill="white")
    c.arrow((4.35, 1.4), (4.9, 2.15), color=ENERGY, width=1.4)
    words(c, 4.55, 0.7, "voltage", colour=GREY)
    words(c, 2.75, 3.0, "platinum", pos="right")
    words(c, 0.2, 5.6, "platinum with a tenth of rhodium", pos="right", colour=SMOKE)
    c.segment((3.6, 5.35), (3.6, 4.05), color=SMOKE, width=0.6)
    at = plot(c, (7.4, 1.1, 12.9, 5.0), (1895, 1906), (1700, 1900), (1896, 1899, 1902, 1905), (1700, 1750, 1800, 1850, 1900), "year of the measurement", "coal gas in a Bunsen burner, °C", grid=True)
    for year, t in ((1896, 1770), (1899, 1830), (1902, 1780), (1905, 1871)):
        dot(c, at(year, t), ENERGY)
        words(c, at(year, t)[0], at(year, t)[1] - 0.32, str(t))
