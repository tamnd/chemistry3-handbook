"""T4, Chapter 8: the ring of chlorine for one tonne of pigment"""

from _t4_08 import arrow, band, CHLORINE_INK, GONE, GREY, MASS, page, panel, says, TITAN_INK, WHITE, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-08-chloride-way", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two boxes. Left: ore meets chlorine, right: the vapour meets oxygen. On top 2.37 tonnes of titanium tetrachloride go from left to right, below 1.78 tonnes of chlorine go back from right to left. Into the left box go 1.00 tonne of ore and 0.15 of carbon, out of it 0.55 of carbon dioxide. Into the right box go 0.40 tonnes of oxygen, out of it comes 1.00 tonne of white pigment. A thin arrow with a bar leaves the left box: some chlorine goes out with the iron.")
def f(c):
    page(c, FULL, H)
    s = 0.42
    assert round(WHITE["tetrachloride"], 2) == 2.37 and round(WHITE["chlorine"], 2) == 1.78
    panel(c, 3.4, 2.4, 5.4, 6.1, GREY)
    panel(c, 8.2, 2.4, 10.2, 6.1, GREY)
    words(c, 4.4, 4.25, ["ore meets", "chlorine"])
    words(c, 9.2, 4.25, ["the vapour", "meets", "oxygen"])
    band(c, (5.4, 5.35), (8.2, 5.35), s * WHITE["tetrachloride"], TITAN_INK)
    words(c, 6.8, 6.25, [r"$\mathrm{TiCl_4}$, a vapour", f"{WHITE['tetrachloride']:.2f} t"], colour=TITAN_INK)
    band(c, (5.4, 3.1), (8.2, 3.1), s * WHITE["chlorine"], CHLORINE_INK)
    arrow(c, [(7.6, 3.1), (6.0, 3.1)], "round")
    words(c, 6.8, 2.3, ["chlorine goes back", f"{WHITE['chlorine']:.2f} t"], colour=CHLORINE_INK)
    for y, name, much, ink in ((5.3, "ore", 1.0, TITAN_INK), (4.1, "carbon", WHITE["carbon"], GREY)):
        band(c, (1.9, y), (3.4, y), s * much, ink)
        words(c, 1.75, y, [name, f"{much:.2f} t"], pos="left", colour=ink)
    band(c, (1.9, 3.0), (3.4, 3.0), s * WHITE["carbon dioxide"], GREY)
    c.path([(2.9, 3.0), (2.2, 3.0)], color=GREY, width=1.2, arrow="->")
    words(c, 1.75, 3.0, [r"$\mathrm{CO_2}$", f"{WHITE['carbon dioxide']:.2f} t"], pos="left", colour=GREY)
    band(c, (10.2, 5.3), (11.7, 5.3), s * 1.0, TITAN_INK)
    words(c, 11.8, 5.3, ["white", "1.00 t"], pos="right", colour=TITAN_INK)
    band(c, (10.2, 3.1), (11.7, 3.1), s * WHITE["oxygen"], MASS)
    c.path([(11.4, 3.1), (10.6, 3.1)], color=MASS, width=1.2, arrow="->")
    words(c, 11.8, 3.1, ["oxygen", f"{WHITE['oxygen']:.2f} t"], pos="right", colour=MASS)
    arrow(c, [(4.4, 2.4), (4.4, 1.35)], "gone")
    words(c, 4.4, 0.85, "some chlorine leaves with the iron", colour=GONE)
    says(c, 13.3, 0.4, "computed")
