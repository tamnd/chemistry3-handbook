"""T4, Chapter 3, opening. Where is hydrogen: in the gas pipe, in the tap, in the air."""

from _t4_03 import FULL, GREY, METAL, WATER, figure, molar, page, panel, pt, rect, tint, words

H = 2.5


@figure("t4-03-opening-where-is-the-hydrogen", size=(FULL, H), kind="drawing",
        alt="Three places to look for hydrogen. A gas pipe with methane: a quarter of its mass is hydrogen, bound to carbon. A water tap: eleven percent of the mass is hydrogen, bound to oxygen. A cube of air of one cubic metre: half a millilitre of free hydrogen.")
def way(c):
    page(c, FULL, H)
    assert round(100 * 2 * molar("H2") / molar("CH4")) == 25 and round(100 * molar("H2") / molar("H2O")) == 11
    panel(c, 0.1, 0.1, 4.4, 6.2, "The gas pipe")
    rect(c, 0.4, 3.0, 4.1, 4.4, width=1.1, fill=tint(METAL, 0.6))
    rect(c, 0.4, 3.12, 4.1, 4.28, colour=None, fill="#ffffff")
    for x, t in ((1.0, 10), (2.25, 40), (3.5, 65)):
        pt.molecule(c, (x, 3.7), "CH4", r=0.22, turn=t)
    words(c, 2.25, 1.9, ["a quarter of the mass,", "bound to carbon"])
    words(c, 2.25, 0.7, "25 percent", colour=WATER)
    panel(c, 4.55, 0.1, 8.95, 6.2, "The water tap")
    c.path([(5.3, 4.9), (6.9, 4.9), (6.9, 4.45), (6.6, 4.45), (6.6, 4.65), (5.3, 4.65)], closed=True, width=1.1, fill=tint(METAL, 0.5))
    c.segment((6.1, 4.9), (6.1, 5.2), width=1.6)
    c.segment((5.8, 5.2), (6.4, 5.2), width=2.0)
    for x, y, t in ((6.75, 3.95, 20), (6.5, 3.05, 110), (7.75, 3.4, 60)):
        pt.molecule(c, (x, y), "H2O", r=0.22, turn=t)
    words(c, 6.75, 1.9, ["a ninth of the mass,", "bound to oxygen"])
    words(c, 6.75, 0.7, "11 percent", colour=WATER)
    panel(c, 9.1, 0.1, 13.35, 6.2, "The air")
    x, y, s, d = 10.0, 2.9, 1.8, 0.55
    c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color=GREY, width=1.0)
    c.path([(x, y + s), (x + d, y + s + d), (x + s + d, y + s + d), (x + s, y + s)], color=GREY, width=1.0)
    c.path([(x + s + d, y + s + d), (x + s + d, y + d), (x + s, y)], color=GREY, width=1.0)
    for px, py, m, t in ((10.4, 3.3, "N2", 20), (11.2, 3.5, "N2", 80), (10.5, 4.25, "O2", -30), (11.35, 4.3, "N2", 50)):
        pt.molecule(c, (px, py), m, r=0.2, turn=t)
    words(c, 11.2, 1.9, ["free hydrogen, but in", "one cubic metre only"])
    words(c, 11.2, 0.7, "0.5 mL", colour=WATER)
