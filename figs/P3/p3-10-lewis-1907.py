"""P3, Chapter 10, fig:mix-lewis-1907. Four years of the chapter on a line."""

from _p3 import page
from _p3_10 import FIRST, HENRY, SECOND, lines

from chb.figlib import FULL, figure

H = 2.4
YEARS = ((1803, "Henry", ("gas in water:", "twice the pressure,", "twice the gas"), HENRY, 1.75), (1887, "Raoult", ("solvent: pressure", "falls with the", "mole fraction"), "ink", 5.0),
         (1900, "Zawidzki", ("measured: both", "parts, for the", "whole range"), FIRST, 8.35), (1907, "Lewis", ("activity: one law", "and a number", "you measure"), SECOND, 11.7))


@figure("p3-10-lewis-1907", size=(FULL, H), kind="story",
        alt="A line of time from 1800 to 1910 with four marks. 1803 Henry: twice the pressure, twice the gas. 1887 Raoult: the pressure of the solvent falls with the mole "
            "fraction. 1900 Zawidzki: both parts of the pressure measured for the whole range. 1907 Lewis: activity, one law and a number that you measure.")
def timeline(c):
    page(c, FULL, H)
    y = 1.5

    def at(year):
        return 0.8 + 11.6 * (year - 1800) / 110

    c.path([(0.5, y), (13.0, y)], arrow="->", width=1.2)
    for year in range(1800, 1911, 10):
        c.segment((at(year), y - 0.1), (at(year), y + 0.1), width=0.7)
    for year in (1800, 1850, 1900):
        c.text((at(year), y - 0.2), str(year), pos="below", color="mutedtext")
    for year, name, words, colour, x in YEARS:
        c.segment((at(year), y), (x, 2.75), color=colour, width=0.9)
        c.points([(at(year), y)], r=3, color=colour)
        c.text((x, 5.5), f"{year}, {name}", color=colour)
        lines(c, (x, 4.0), words, size="footnotesize")
