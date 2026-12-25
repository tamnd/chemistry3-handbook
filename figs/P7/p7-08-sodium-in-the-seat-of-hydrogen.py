"""P7, Chapter 8, fig:wal-sodium-in-the-seat. The skin of the glass: a sketch of its net with places for one plus ion."""

from _p7 import ANION, CATION, STRUT, page, tint
from _p7_08 import BACK, H, MARK, NA, sodium, water

from chb.figlib import FULL, figure

SEATS = 4


def proton(c, x, y, r=0.33):
    c.circle((x, y), r, color=CATION, width=1.0, fill=tint(CATION, 0.75), layer=MARK)
    c.text((x, y), H)


@figure("p7-08-sodium-in-the-seat-of-hydrogen", size=(FULL, 2.9), kind="drawing",
        alt="Two pieces of the skin of the glass. Each is a net of silicon and oxygen, with four oxygen atoms with a minus charge at its edge to the water. Left, "
            "in an acid or in plain water: a hydrogen ion sits on each of the four. Right, in a strong base with much sodium: sodium ions sit on "
            "three of them and one hydrogen ion is left.")
def seat(c):
    page(c, FULL, 2.9)
    for x0, words, taken in ((0.4, "most liquids", ()), (7.0, "strong base, much sodium", (0, 2, 3))):
        x1 = x0 + 6.0
        water(c, x0, 3.55, x1, 6.4)
        c.path([(x0, 1.2), (x1, 1.2), (x1, 3.55), (x0, 3.55)], closed=True, color=None, fill="black!5", layer=BACK)
        at = [x0 + 0.85 + 1.43 * k for k in range(SEATS)]
        for k, x in enumerate(at):
            c.segment((x, 2.75), (x, 3.35), width=1.2)
            c.segment((x, 2.75), (x, 1.75), width=1.2)
            c.segment((x, 1.75), (x, 1.2), width=1.2)
            if k:
                c.segment((at[k - 1], 2.75), (x, 2.75), width=1.2)
                c.segment((at[k - 1], 1.75), (x, 1.75), width=1.2)
                for y in (2.75, 1.75):
                    c.circle(((at[k - 1] + x) / 2, y), 0.13, color=ANION, width=0.9, fill="white", layer=MARK)
            c.segment((x, 2.75), (x + (0.45 if k == SEATS - 1 else -0.45 if k == 0 else 0), 2.75), width=1.2)
            for y in (2.75, 1.75):
                c.circle((x, y), 0.17, color="ink", width=0.8, fill="ink", layer=MARK)
            c.circle((x, 2.25), 0.13, color=ANION, width=0.9, fill="white", layer=MARK)
            c.circle((x, 3.42), 0.21, color=ANION, width=1.1, fill="white", layer=MARK)
            c.segment((x - 0.1, 3.42), (x + 0.1, 3.42), color=ANION, width=1.0, layer=MARK)
            if k in taken:
                sodium(c, x, 3.95, 0.24)
            else:
                proton(c, x, 4.05)
        free = [(at[0] + 0.7, 5.6), (at[2] + 0.3, 5.1), (at[3] - 0.1, 5.8)] if not taken else [(x0 + 0.7 + 0.92 * k, 5.05 + 0.75 * (k % 2)) for k in range(6)]
        for p in free:
            (sodium(c, *p, 0.24) if taken else proton(c, *p))
        c.text(((x0 + x1) / 2, 6.4), STRUT + words, pos="above", gap=1)
    y = 0.55
    for x, words, draw in ((0.75, "silicon", "si"), (2.9, "oxygen", "o"), (5.0, "place with a minus", "seat"), (8.95, NA, "na")):
        if draw == "na":
            sodium(c, x, y, 0.17)
        else:
            c.circle((x, y), {"si": 0.15, "o": 0.13, "seat": 0.19}[draw], color="ink" if draw == "si" else ANION, width=1.0, fill="ink" if draw == "si" else "white")
        if draw == "seat":
            c.segment((x - 0.1, y), (x + 0.1, y), color=ANION, width=1.0, layer=MARK)
        c.text((x + 0.28, y), STRUT + words, pos="right", gap=0)
    c.text((10.2, y), STRUT + "above the net: water", pos="right", gap=0, color="mutedtext")
