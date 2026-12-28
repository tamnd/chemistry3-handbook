"""P10, Chapter 7, opening. A strip of linen, one count and two dates."""

from _p10_07 import CARBON, COUNT, chances, hill, linen, page, plot, ranges, says, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"
HELD = ranges(2250, 25, -900, -1)
assert [(a, b) for a, b, _ in HELD] == [(-389, -350), (-311, -207)]


@figure("p10-07-opening-linen-with-two-dates", size=(FULL, H), kind="drawing",
        alt="Left, a small strip of old linen with frayed threads. An arrow with the count 2,250 plus or minus 25 BP leads to a line of years. On it stand two dark hills with a gap between them: 390 to 350 BC, or 310 to 205 BC.")
def draw(c):
    page(c, FULL, H)
    linen(c, 0.35, 2.6, 3.5, 4.5)
    words(c, 1.95, 2.05, "a strip of linen")
    c.arrow((4.0, 3.55), (6.0, 3.55), color=CARBON, width=2.2)
    words(c, 5.0, 4.3, ["one count:", r"2,250 $\pm$ 25 BP"], colour=CARBON)
    at = plot(c, (6.6, 1.5, 13.0, 4.3), (-450, -150), (0, 1.05), (-400, -300, -200), (), "", "", tick=lambda y: f"{-y} BC")
    p = chances(2250, 25, -900, -1)
    hill(c, at, p, -450, -150, max(p.values()), HELD)
    for x, y, what in ((-372, 1.38, ["390 to", "350 BC"]), (-255, 1.38, ["310 to", "205 BC"])):
        words(c, *at(x, y), what, colour=COUNT)
    words(c, *at(-318, 1.3), "or")
    says(c, 13.35, 0.3, "our count, computed on IntCal20")
