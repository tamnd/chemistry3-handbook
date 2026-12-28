"""T4, Chapter 1, problem. Street lamps, a gasworks and a pit for tar."""

from _t4_01 import FULL, GREY, MASS, TAR, arrow, figure, lamp, page, rect, says, words, works

COLOURS = "real"
H = 2.35


@figure("t4-01-problem-town-lamps", size=(FULL, H), kind="drawing",
        alt="A gasworks in the middle. Coal goes in from the left. A pipe leads to a row of street lamps on the right with the words 10,000 lamps and 0.14 cubic metres of gas in an hour for each. An arrow says 280 cubic metres of gas from one ton of coal. A pit with black tar lies under the works, with 6.2 percent of the coal.")
def way(c):
    page(c, FULL, H)
    base = 2.7
    c.segment((0.2, base), (3.7, base), color=GREY, width=1.2)
    c.segment((5.9, base), (13.3, base), color=GREY, width=1.2)
    c.path([(0.4, base), (2.2, base), (1.3, base + 0.95)], closed=True, color="ink", width=1.0, fill="#4A4D52")
    words(c, 1.3, base + 1.3, "coal: ? tons")
    works(c, 3.6, base, 1.0)
    arrow(c, [(2.35, base + 0.4), (3.5, base + 0.4)], colour=MASS, width=1.6)
    arrow(c, [(6.0, base + 0.4), (8.4, base + 0.4)], colour="#B7860B", width=2.0)
    words(c, 7.2, base + 1.05, ["280 m³ of gas", "from one ton"])
    for k in range(6):
        lamp(c, 8.9 + 0.8 * k, base, 1.9)
    words(c, 10.9, base + 2.65, ["10,000 lamps, and each", "burns 0.14 m³ in an hour"])
    rect(c, 3.7, 1.2, 5.9, base, width=1.2, fill=TAR)
    words(c, 4.8, 2.0, "tar", colour="white")
    words(c, 6.15, 1.95, r"6.2 \% of the mass of the coal", pos="right")
    says(c, 13.2, 0.35, "our round numbers")
