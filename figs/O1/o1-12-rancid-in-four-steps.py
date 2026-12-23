"""O1, Chapter 12, fig:rad-rancid. A piece of an oil chain: chain, radical, peroxyl radical, peroxide, and the break of the peroxide."""

from _o1_12 import WRONG, arrow, mark, page, put, skeletal, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o1-12-rancid-in-four-steps", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four particles in a row, joined by arrows. A chain piece with two double bonds loses a hydrogen from the carbon between them. The radical "
            "takes up oxygen at one end of its five carbons. The peroxyl radical gets a hydrogen from the next chain and is a peroxide. The weak "
            "bond between its two oxygen atoms breaks and gives two radicals.")
def rancid(c):
    page(c, FULL, H)
    left, right, up, low = 0.5, 7.6, 6.1, 2.3
    a = put(c, lambda cc, p: skeletal(cc, "hepta-2z-5z-diene", p, bond=0.8), left, up)
    b = put(c, lambda cc, p: skeletal(cc, "hepta-2z-5z-dien-4-yl-radical", p, bond=0.8), right, up)
    d = put(c, lambda cc, p: skeletal(cc, "hepta-dienyl-peroxyl-radical", p, bond=0.8), right, low)
    e = put(c, lambda cc, p: skeletal(cc, "hepta-dienyl-hydroperoxide", p, bond=0.8), left, low)
    mark(c, a.at[3], WRONG, r=0.27, k=0.55)
    mark(c, b.at[1], WRONG, r=0.27, k=0.55)
    mark(c, d.at[8], WRONG, r=0.27, k=0.55)
    mark(c, (e.at[7] + e.at[8]) / 2, WRONG, r=0.27, k=0.55)
    words(c, a.box[0], up + 1.55, "1  a chain", pos="right")
    words(c, right, up + 1.55, "2  a radical", pos="right")
    words(c, right, low + 1.6, "3  a peroxyl radical", pos="right")
    words(c, left, low + 1.6, "4  a peroxide", pos="right")
    arrow(c, (5.4, up), (7.1, up))
    words(c, 6.25, up + 0.9, "a radical takes", "mutedtext")
    words(c, 6.25, up + 0.4, "the hydrogen", "mutedtext")
    arrow(c, (12.4, up - 0.9), (12.4, low + 1.5))
    words(c, 12.2, (up + low) / 2 + 0.3, "oxygen joins", "mutedtext", pos="left")
    arrow(c, (7.1, low), (5.4, low))
    words(c, 6.25, low - 0.45, "the next chain", "mutedtext")
    words(c, 6.25, low - 0.95, "gives a hydrogen", "mutedtext")
    words(c, left, 0.4, "O-O breaks: two radicals more", WRONG, pos="right")
