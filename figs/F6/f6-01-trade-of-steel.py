"""F6, Chapter 1, fig:fcm-trade. Where the steel from the south of India went, with the source of each line.

The Periplus names iron and steel from India and duty at Alexandria; Tavernier in 1679 writes of steel from Golconda for Persia (both
after Srinivasan 1994 and Sasisekaran and Raghunatha Rao 2001). Damascus is on the map for its name only."""

from _f6_01 import FULL, GREY, SLIP, SOURCE, figure, land, page, say, tint

VIOLET = "#6D28D9"


@figure("f6-01-trade-of-steel", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="A map from Egypt to India. One line joins the south of India with Alexandria, with the words Periplus, a handbook for sailors. A second line joins Golconda with Persia, with the "
            "words Tavernier, 1679. Damascus is a hollow mark without a line, with the words only the name.")
def trade(c):
    page(c, FULL, 2.75)
    at, h = land(c, 0.05, 0.05, 13.35, window=(22, 98, 4, 40.5), stretch=1.06)
    alexandria, damascus, persia, golconda, kodumanal = at(29.9, 31.2), at(36.3, 33.5), at(55, 32), at(78.4, 17.4), at(77.5, 11.1)
    c.path([(kodumanal[0] - 0.15, kodumanal[1] + 0.05), at(66, 11), at(52, 13.6), at(43.6, 12.0), at(38, 20.5), (alexandria[0] + 0.12, alexandria[1] - 0.2)], color=SOURCE, width=1.8, arrow="->")
    c.path([(golconda[0] - 0.12, golconda[1] + 0.12), (persia[0] + 0.3, persia[1] - 0.25)], color=VIOLET, width=1.8, arrow="->")
    for p, words, side in ((alexandria, "Alexandria", "right"), (golconda, "Golconda", "right"), (kodumanal, "Kodumanal", "right")):
        c.circle(p, 0.1, color="ink", fill="ink", width=0.5)
        say(c, p[0] + (0.2 if side == "right" else -0.2), p[1] + 0.06, words, pos=side)
    c.circle(persia, 0.32, color=VIOLET, fill=tint(VIOLET, 0.75), width=1.0, dash="dashed")
    say(c, persia[0] + 0.45, persia[1] + 0.12, "Persia", pos="right")
    c.circle(damascus, 0.11, color=SLIP, fill="white", width=1.6)
    say(c, damascus[0] - 0.1, damascus[1] + 0.42, "Damascus: only the name", pos="right", color=SLIP)
    x, y = at(56, 15.6)
    say(c, x, y, "in the Periplus", color=SOURCE)
    x, y = at(70, 27.3)
    say(c, x, y + 0.15, "Tavernier, 1679", pos="right", color=VIOLET)
