"""M1, Chapter 9, fig:cop-time-line-of-copolymers. The years of the chapter."""

from _m1_09 import ONE, dot, lines, page, words
from chb.figlib import FULL, figure


@figure("m1-09-time-line-of-copolymers", size=(FULL, 1.9), aspect="auto", kind="story",
        alt="A line of years. 1929 a rubber from two monomers. 1944 the copolymer equation, in three papers of one year. 1950 the straight line. 1965 the fit of a curve. 2025 and 2026 itaconates, a review of the errors and new recommendations.")
def time_line_of_copolymers(c):
    page(c, FULL, 1.9)
    c.arrow((0.4, 2.3), (13.2, 2.3), color="ink", width=1.3)
    for x, year, rows, up in ((1.2, "1929", ("rubber from two", "monomers: Bock"), True), (3.9, "1944", ("the equation: three", "papers in one year" ), False), (6.2, "1950", ("the straight line:", "Fineman and Ross"), True), (8.6, "1965", ("a curve is fitted:", "Tidwell, Mortimer"), False), (11.9, "2025", ("the errors are", "looked at again"), True)):
        dot(c, (x, 2.3), colour=ONE)
        words(c, x, 2.7 if not up else 1.9, year, colour=ONE)
        lines(c, x, 3.7 if up else 1.2, rows)
