"""B2, Chapter 12: the books of one glucose with four empty places."""

from _b2_12 import GREY, page, sheet, words

from chb.figlib import FULL, figure

H = 2.1


@figure("b2-12-check-round", size=(FULL, H), aspect="auto", kind="story",
        alt="A table with two halves. Left: what goes in for one glucose: 6 CO2, and empty places for ATP, NADPH and photons without the ring road. Right: 6 O2 come off, "
            "36 carbon atoms are in the threes, 6 leave, and an empty place for those that come back.")
def books(c):
    page(c, FULL, H)
    ways = ((0.4, [("goes in", "number"), ("CO₂", "6"), ("ATP", "?"), ("NADPH", "?"), ("photons, no ring road", "?")]),
            (7.1, [("happens", "number"), ("O₂ comes off", "6"), ("C atoms in the threes", "36"), ("C atoms that leave", "6"), ("C atoms that come back", "?")]))
    for x, rows in ways:
        mid = sheet(c, x, 4.4, (4.4, 1.5), [(a, "" if b == "?" else b) for a, b in rows], 0.72)
        for (_, b), y in zip(rows, mid, strict=True):
            if b == "?":
                c.rounded_rect(x + 4.7, y - 0.25, x + 5.6, y + 0.25, 0.06, fill="#FFF7E0", color=GREY, width=1.0)
    words(c, 6.73, 5.0, "one glucose: two rounds with three CO₂ each", "mutedtext")
