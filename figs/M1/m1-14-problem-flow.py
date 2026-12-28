"""M1, Chapter 14: the plastic of the year 2019 with one missing number."""

from _m1_14 import GREY, LOOSE, RADICAL, RIGHT, THREE, WRONG, bar, lines, page, panel, stream, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-problem-flow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Streams from left to right in million tonnes for the year 2019. Made: 460 goes into the box in use. Waste: 353 comes out of it "
             "and parts into 33 recycled, 67 burnt, a question mark for landfills, and 79 astray.")
def one_year(c):
    page(c, FULL, H)
    S = 0.0098
    bar(c, 0.35, 1.0, 0.6, 1.0 + 460 * S, GREY, 0.3)
    stream(c, 0.6, 3.3, 1.0, 1.0, 460 * S, THREE)
    words(c, 1.95, 1.0 + 230 * S, "made: 460")
    panel(c, 3.3, 0.75, 5.3, 5.75, THREE, k=0.8)
    lines(c, 4.3, 3.25, ("in use",), "ink")
    stream(c, 5.3, 8.0, 1.0, 1.0, 353 * S, LOOSE)
    words(c, 6.6, 1.0 + 176 * S, "waste: 353")
    low, end_ = 1.0, 0.55
    for name, m, ink, seen in (("astray", 79, WRONG, "79"), ("landfills", 174, GREY, "?"), ("burnt", 67, RADICAL, "67"), ("recycled", 33, RIGHT, "33")):
        stream(c, 8.0, 9.9, low, end_, m * S, ink)
        words(c, 10.05, end_ + m * S / 2, f"{seen} {name}" if seen != "?" else "? landfills", ink if ink != GREY else "ink", "right")
        low += m * S
        end_ += m * S + 0.45
    words(c, 0.35, 6.0, "the year 2019, in million tonnes", "mutedtext", "right")
