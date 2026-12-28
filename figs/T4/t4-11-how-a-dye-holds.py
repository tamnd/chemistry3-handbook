"""T4, Chapter 11, fig:btx-how-a-dye-holds. Acid dye on wool, direct dye on cotton, disperse dye in polyester, reactive dye bonded to cotton."""

from _t4_11 import COTTON, FULL, GREY, NITRO, OXY, POLY, WOOL, f, figure, math, page, rect, strand, tint, words

H = 2.75
DYE = "#C8202F"


def dye(c, x, y, long=1.0, turn=0.0):
    """A dye as a short bar with rounded ends."""
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    p, q = (x - long * u, y - long * v), (x + long * u, y + long * v)
    c.segment(p, q, color=DYE, width=6.0)
    for e in (p, q):
        c.circle(e, 0.1, color=DYE, width=0.4, fill=DYE)


@figure("t4-11-how-a-dye-holds", size=(FULL, H), kind="drawing",
        alt="Four cards. Acid dye on wool: a red bar with a minus sign next to a plus sign of the fibre. Direct dye on cotton: a long red bar flat along the strand with many dotted lines. Disperse dye in polyester: short red bars inside the wide fibre. Reactive dye on cotton: a red bar joined to the strand by a black bond.")
def draw(c):
    page(c, FULL, H)
    cards = (("acid dye", "on wool", WOOL), ("direct dye", "on cotton", COTTON), ("disperse dye", "in polyester", POLY), ("reactive dye", "on cotton", COTTON))
    for k, (name, where, ink) in enumerate(cards):
        x = 1.72 + 3.38 * k
        c.rounded_rect(x - 1.58, 0.15, x + 1.58, 6.8, 0.12, color=GREY, width=0.9, fill="#ffffff")
        words(c, x, 6.3, name)
        words(c, x, 0.65, where, colour="mutedtext")
        y = 3.0
        if k == 2:
            rect(c, x - 1.45, 1.9, x + 1.45, 4.9, ink, 0.9, tint(ink, 0.55))
            for u, v, t in ((-0.7, 4.25, 20), (0.7, 3.9, -35), (-0.55, 2.8, -15), (0.75, 2.55, 40)):
                dye(c, x + u, v, 0.32, t)
            continue
        strand(c, x - 1.45, x + 1.45, y - 0.9, ink, 0.34, 0.12 if k == 0 else 0.02, 2)
        if k == 0:
            for u in (-0.75, 0.75):
                c.circle((x + u, y - 0.42), 0.21, color=OXY, width=0.9, fill="#ffffff")
                c.text((x + u, y - 0.42), "$+$", pos="center", color=OXY, gap=0)
                c.circle((x + u, y + 0.32), 0.21, color=NITRO, width=0.9, fill="#ffffff")
                c.text((x + u, y + 0.32), "$-$", pos="center", color=NITRO, gap=0)
                c.segment((x + u, y - 0.19), (x + u, y + 0.09), width=1.0, dash="dotted")
                c.segment((x + u, y + 0.55), (x + u, y + 0.85), color=DYE, width=1.2)
            dye(c, x, y + 0.95, 1.0)
        elif k == 1:
            dye(c, x, y - 0.05, 1.25)
            for i in range(9):
                u = -1.2 + 0.3 * i
                c.segment((x + u, y - 0.67), (x + u, y - 0.2), width=1.0, dash="dotted")
        else:
            c.text((x, y - 0.18), f("O"), pos="center", color=OXY, gap=0)
            c.segment((x, y - 0.68), (x, y - 0.4), width=1.6)
            c.segment((x, y + 0.04), (x, y + 0.85), width=1.6)
            dye(c, x, y + 0.95, 0.9)
