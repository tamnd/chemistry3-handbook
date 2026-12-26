"""O3, Chapter 3: barriers through the years."""

from _o3_03 import reported
from _o3_03_draw import FULL, page, axes, EMPTY_INK, FULL_INK, measured, words, figure


@figure("o3-03-barriers-through-the-years", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Reported hills in kilojoules per mole against the year. Ethane in blue: 1.5 in 1932, at least 8.4 in 1937, then "
            "13.2, 12.6, 11.5, 12.0, 12.7, 12.3 and 12.4, and a computed value of 14.6 in 1967. Propane in orange: eleven "
            "values between 12.3 and 15.4 from 1937 to 1970, more than 11.3 in 1960, and a computed 15.0 in 1968. Lines at "
            "12.4 and 13.8.")
def barriers_through_the_years(c):
    page(c, FULL, 3.0)
    at = axes(c, (1.35, 12.2, 1.15, 6.6), (1930, 1972), (0, 17), [1930, 1940, 1950, 1960, 1970], [0, 5, 10, 15], "year", "reported hill, kJ/mol")
    for name, ink, end_value in (("ethane", FULL_INK, 12.384), ("propane", EMPTY_INK, 13.765)):
        c.segment(at(1930, end_value), at(1972, end_value), color=ink, width=0.8, dash="dashed" if name == "propane" else "solid")
        words(c, at(1972.5, 0)[0], at(0, end_value)[1] + (0.12 if name == "propane" else -0.12), name, ink, pos="right")
        seen = {}
        for year, sign, value, error, who, sort in reported(name):
            if sort == "adopted":
                continue
            n = seen.get((year, round(value, 1)), 0)
            seen[year, round(value, 1)] = n + 1
            x, y = at(year + (0.35 if name == "propane" else -0.35), value)
            if sign:
                c.arrow((x, y), (x, y + 0.75), color=ink, width=0.9)
            if sort == "computed":
                c.circle((x, y), 0.09, fill="white", color=ink, width=1.1)
            else:
                measured(c, x, y, colour=ink, r=0.085)
    words(c, at(1933, 0)[0], at(0, 1.5)[1], "Eyring 1932: 1.5", FULL_INK, pos="right")
    words(c, at(1938, 0)[0] + 0.1, at(0, 8.0)[1], "at least 8.4", FULL_INK, pos="right")
    words(c, at(1961, 0)[0] + 0.1, at(0, 10.9)[1], "more than 11.3", EMPTY_INK, pos="right")
    c.circle(at(1951, 5.0), 0.09, fill="white", color="ink", width=1.1)
    words(c, at(1952, 0)[0], at(0, 5.0)[1], "empty point: computed from electrons", pos="right")
    measured(c, *at(1951, 3.4), r=0.085)
    words(c, at(1952, 0)[0], at(0, 3.4)[1], "full point: from measurements", pos="right")
