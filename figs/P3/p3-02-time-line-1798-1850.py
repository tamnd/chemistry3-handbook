"""P3, Chapter 2, fig:acc-time-line. Fifty years from a cannon to a number, as joule1850 tells it."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint

from chb.figlib import FULL, figure

W, H = FULL, 2.75
EVENTS = ((1798, 1, 1.55, HEAT, ("1798", "Rumford: the cannon", "makes heat without end")), (1799, -1, 1.9, HEAT, ("then", "Davy rubs ice,", "and it melts")),
          (1842, 1, 7.5, GREY, ("1842", "Mayer shakes water:", "12 to 13 °C")), (1843, -1, 8.0, WORK, ("1843", "Joule, two ways:", "838 and 770")),
          (1845, 1, 10.35, WORK, ("1845", "first paddle:", "890")), (1847, 1, 12.35, WORK, ("1847", "better paddle:", "781 to 788")), (1850, -1, 11.6, WORK, ("1850", "forty experiments:", "772")))


@figure("p3-02-time-line-1798-1850", size=(W, H), kind="map",
        alt="A time line from 1795 to 1852. 1798: Rumford, the cannon makes heat without end. Then Davy rubs ice and it melts. 1842: Mayer shakes water from 12 to 13 degrees Celsius. 1843: Joule in two ways, 838 and 770. 1845: "
            "his first paddle wheel, 890. 1847: a better wheel, 781 to 788. 1850: forty experiments, 772.")
def line(c):
    page(c, W, H)

    def at(year):
        return 0.6 + 11.9 * (year - 1795) / 57

    y = 3.55
    c.arrow((0.1, y), (13.35, y), color="ink", width=1.4)
    for year in (1800, 1810, 1820, 1830, 1840, 1850):
        c.segment((at(year), y - 0.1), (at(year), y + 0.1), color="ink", width=0.8)
        if year in (1810, 1820, 1830):
            c.text((at(year), y - 0.38), STRUT + str(year), color="mutedtext")
    for year, side, x, colour, words in EVENTS:
        c.path([(at(year), y), (at(year), y + 0.45 * side), (x, y + 0.9 * side)], color=colour, width=0.9)
        c.circle((at(year), y), 0.11, color=colour, width=1.0, fill=tint(colour, 0.4), n=20)
        for k, t in enumerate(words):
            z = y + (2.3 - 0.47 * k if side > 0 else -1.15 - 0.47 * k)
            c.text((x, z), STRUT + (r"\textbf{" + t + "}" if k == 0 else t), color=colour if k == 0 else "ink")
    c.text((6.7, 0.3), STRUT + "the numbers: foot-pounds for one pound of water and one degree Fahrenheit", color="mutedtext")
