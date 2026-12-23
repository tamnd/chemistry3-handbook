"""P3, Chapter 1, fig:zer-time-line. Six dates of the thermometer (nistkelvinhistory, sharp2025, sibrochure2019)."""

from _p3 import GREY, STRUT, page, tint
from _p3_01 import COLD, WARM

from chb.figlib import FULL, figure

W, H = FULL, 2.7
EVENTS = ((1724, 1, 1.35, WARM, ("1724", "Fahrenheit:", "a scale of a liquid")), (1735, -1, 1.7, WARM, ("1730s", "Réaumur and Delisle", "with other scales")),
          (1848, 1, 5.8, COLD, ("1848", "Kelvin: a scale", "that starts at the cold end")), (1939, -1, 7.55, GREY, ("1939", "the zeroth law", "gets its number")),
          (1954, 1, 9.6, COLD, ("1954", "one point: water", "at 273.16 K")), (2019, -1, 11.7, WARM, ("2019", "the kelvin from the", r"constant $k_\mathrm{B}$")))


@figure("p3-01-time-line-of-thermometers", size=(W, H), kind="map",
        alt="A time line from 1700 to 2025. 1724: Fahrenheit, a scale of a liquid. 1730s: Réaumur and Delisle with other scales. 1848: Kelvin, a scale that starts at the cold end. 1939: the zeroth law gets "
            "its number. 1954: one point, water at 273.16 kelvin. 2019: the kelvin from the constant k.")
def line(c):
    page(c, W, H)

    def at(year):
        return 0.3 + 12.8 * (year - 1700) / 325

    y = 3.35
    c.arrow((0.1, y), (13.35, y), color="ink", width=1.4)
    for year in (1700, 1750, 1800, 1850, 1900, 1950, 2000):
        c.segment((at(year), y - 0.1), (at(year), y + 0.1), color="ink", width=0.8)
        if year in (1700, 1800, 1900, 2000):
            c.text((at(year), y - 0.38), STRUT + str(year), size="footnotesize", color="mutedtext")
    for year, side, x, colour, words in EVENTS:
        c.path([(at(year), y), (at(year), y + 0.55 * side), (x, y + 0.95 * side)], color=colour, width=0.9)
        c.circle((at(year), y), 0.11, color=colour, width=1.0, fill=tint(colour, 0.4), n=20)
        for k, t in enumerate(words):
            z = y + (2.35 - 0.47 * k if side > 0 else -1.2 - 0.47 * k)
            c.text((x, z), STRUT + (r"\textbf{" + t + "}" if k == 0 else t), color=colour if k == 0 else "ink")
