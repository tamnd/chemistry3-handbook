"""T4, Chapter 11, fig:btx-acid-and-glycol. Terephthalic acid and glycol, and one unit of PET."""

from _t4_11 import FULL, NITRO, OXY, RING, arrow, f, figure, hexa, page, words

H = 2.75


@figure("t4-11-acid-and-glycol", size=(FULL, H), kind="structure",
        alt="Above: terephthalic acid in green, a ring with COOH at both ends, plus glycol in blue, HO CH2 CH2 OH. An arrow down with two molecules of water leaving. Below: one unit of the chain in brackets, the green acid part joined to the blue glycol part.")
def draw(c):
    page(c, FULL, H)
    y = 5.7
    at = hexa(c, 3.0, y, 0.6, turn=0, colour=RING, width=1.7)
    c.segment(at(180), at(180, 0.4), color=RING, width=1.4)
    c.segment(at(0), at(0, 0.4), color=RING, width=1.4)
    c.text(at(180, 0.42), f("HOOC"), pos="left", color=RING, gap=1)
    c.text(at(0, 0.42), f("COOH"), pos="right", color=RING, gap=1)
    c.text((6.2, y), "$+$", pos="center")
    c.text((8.9, y), f("HO-CH2-CH2-OH"), pos="center", color=NITRO)
    words(c, 3.0, 6.75, "terephthalic acid", colour=RING)
    words(c, 8.9, 6.75, "glycol", colour=NITRO)
    arrow(c, [(6.2, 4.75), (6.2, 3.3)], colour="ink")
    c.text((6.6, 4.0), f("2 H2O"), pos="right", color=OXY, gap=0)
    words(c, 7.7, 4.0, "leave", pos="right", colour="mutedtext", gap=0)
    y = 1.9
    at = hexa(c, 4.1, y, 0.6, turn=0, colour=RING, width=1.7)
    c.segment(at(180), at(180, 0.4), color=RING, width=1.4)
    c.segment(at(0), at(0, 0.4), color=RING, width=1.4)
    c.text(at(180, 0.42), f("CO"), pos="left", color=RING, gap=1)
    c.segment((1.9, y), (2.42, y), color=RING, width=1.4)
    c.text(at(0, 0.42), f("CO-O-"), pos="right", color=RING, gap=1)
    c.text((6.55, y), f("CH2-CH2-O"), pos="right", color=NITRO, gap=0)
    c.segment((9.0, y), (9.55, y), color=NITRO, width=1.4)
    for x, s in ((2.12, 1), (9.3, -1)):
        c.path([(x + 0.18 * s, y + 0.95), (x, y + 0.95), (x, y - 0.95), (x + 0.18 * s, y - 0.95)], width=1.3)
    c.text((9.5, y - 0.95), "$n$", pos="center", gap=0)
    words(c, 10.0, y, "one unit of PET", pos="right", gap=0)
