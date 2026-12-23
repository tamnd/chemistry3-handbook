"""O1, Chapter 11, fig:cjg-diene-heats. Two separate double bonds and the two of buta-1,3-diene, measured by their heats."""

from _o1_11 import FIRST, SECOND, fall, hydrogenation, page, shelf, words

from chb.figlib import FULL, figure

H = 2.8
ONE, TWO = hydrogenation("but-1-ene", "butane"), hydrogenation("buta-1,3-diene", "butane")
assert (round(ONE, 1), round(TWO, 1), round(TWO - 2 * ONE, 1)) == (-125.0, -234.4, 15.6)


@figure("o1-11-diene-heats", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Butane as the lowest level. On the left a level 250.0 kilojoules per mole above it, for two double bonds that know nothing of each "
            "other. On the right the measured level of buta-1,3-diene, 234.4 above butane. The difference is 15.6.")
def heats(c):
    page(c, FULL, H)
    per, floor = 4.9 / 250, 1.0
    y0, y1 = floor + 250.0 * per, floor + 234.4 * per
    shelf(c, 0.5, 12.9, floor, "butane", "below")
    shelf(c, 0.5, 5.6, y0, "two separate double bonds", colour="mutedtext")
    shelf(c, 6.6, 12.9, y1, colour="ink")
    words(c, 9.75, y1 - 0.33, "buta-1,3-diene")
    c.segment((5.6, y0), (12.9, y0), color="muted", width=0.7, dash="dashed")
    mid = floor + 125.0 * per
    c.segment((0.5, mid), (5.6, mid), color="mutedtext", width=1.2, dash="dashed")
    fall(c, 2.9, y0, mid, r"$-125.0$", colour=FIRST)
    fall(c, 2.9, mid, floor, r"$-125.0$", colour=FIRST)
    fall(c, 9.75, y1 - 0.65, floor, r"$-234.4$", colour=FIRST)
    c.segment((12.2, y0), (12.2, y1), color=SECOND, width=1.6)
    words(c, 12.3, y0 + 0.3, "$15.6$ lower".replace("$", ""), SECOND, "left")
    words(c, 0.5, floor - 0.62, "heats of adding hydrogen in kJ/mol", "mutedtext", "right")
