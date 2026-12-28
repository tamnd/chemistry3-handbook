"""T4, Chapter 8: the last year of rock, computed from each sheet"""

from _t4_08 import dot, END, graph, GREY, page, PHOSPHATE_INK, says, words

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-08-check-date-of-the-end", size=(FULL, H), aspect="auto", kind="graph",
        alt="Year of the sheet from 2000 to 2025 to the right, the computed last year of rock upwards from 2000 to 2400. Filled dots: 2086, 2134, 2110, 2379, 2319, 2307, 2338, 2349 and 2332. Between the sheets of 2010 and 2011 the dot jumps from 2110 to 2379.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (1998, 2027), (2000, 2400), (1.7, 1.5, 12.4, 5.75), (2000, 2005, 2010, 2015, 2020, 2025), (2000, 2100, 2200, 2300, 2400), "year of the sheet", r"``last year of rock''", down=0.75, xl=("2000", "2005", "2010", "2015", "2020", "2025"), yl=("2000", "2100", "2200", "2300", "2400"))
    sheets = [k for k in sorted(END) if k != 2022]
    c.path([f(k, END[k]) for k in sheets], color=GREY, width=0.8, dash="dashed")
    for k in sheets:
        dot(c, *f(k, END[k]), "measured", PHOSPHATE_INK, 3.2)
    for k, dx, dy in ((2000, 0.1, -0.35), (2010, 0.2, -0.35), (2011, 0.0, 0.35), (2025, 0.1, -0.35)):
        p = f(k, END[k])
        words(c, p[0] + dx, p[1] + dy, f"{END[k]:.0f}")
    says(c, 13.3, 0.35, "computed")
