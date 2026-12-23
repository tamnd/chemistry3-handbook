"""S14, Chapter 3, fig:brg-set-up-of-1912. Tube, hole, crystal and plate, from the side."""

from _s14_03 import FILL, RAY, STEEL, STRUT, View, cube, page, tint

from chb.figlib import FULL, figure


@figure("s14-03-set-up-of-1912", size=(FULL, 2.45), kind="apparatus",
        alt="From left to right: a glass tube that gives X-rays, a wall of lead with a small hole, a blue crystal on a holder, and a photographic plate in a dark box. A thin beam goes through the hole and the crystal to the middle of the plate. Four weaker rays leave the crystal and reach the plate above and below the middle.")
def set_up(c):
    page(c, FULL, 2.45)
    y = 3.35
    c.circle((1.55, y), 0.95, color=STEEL, width=1.1, fill=tint("#0D9488", 0.93))
    for s in (-1, 1):
        c.path([(1.55 + s * 0.9, y + 0.25), (1.55 + s * 1.42, y + 0.25), (1.55 + s * 1.42, y - 0.25), (1.55 + s * 0.9, y - 0.25)], color=STEEL, width=1.1, fill=tint("#0D9488", 0.93))
    c.segment((0.45, y), (1.15, y), color="ink", width=2.2)
    c.path([(1.85, y - 0.42), (2.05, y - 0.42), (1.75, y + 0.42), (1.55, y + 0.42)], closed=True, color="ink", width=0.9, fill="#9CA3AF")
    for v in (-0.9, -0.45, 0.45, 0.9):
        c.segment((1.8, y), (4.3, y + v), color=tint(RAY, 0.45), width=0.8)
    for a, b in ((y + 0.09, y + 1.75), (y - 1.75, y - 0.09)):
        c.path([(4.35, a), (4.75, a), (4.75, b), (4.35, b)], closed=True, color="ink", width=0.9, fill="#6B7280")
    c.segment((1.8, y), (7.05, y), color=RAY, width=1.8)
    c.segment((7.5, y), (11.35, y), color=RAY, width=1.8)
    for v in (-1.35, -0.75, 0.75, 1.35):
        c.segment((7.35, y), (11.35, y + v), color=tint(RAY, 0.3), width=0.9)
        c.path([(11.33, y + v - 0.09), (11.42, y + v - 0.09), (11.42, y + v + 0.09), (11.33, y + v + 0.09)], closed=True, color=None, fill="#111827")
    cube(c, View(7.25, y, 0.72, az=30, el=18), (-0.5, -0.5, -0.5), (0.5, 0.5, 0.5), colour="#1D4ED8", fill=tint("#2563EB", 0.45), hidden=False)
    c.segment((7.25, y - 0.5), (7.25, y - 1.5), color=STEEL, width=3.0)
    c.path([(6.75, y - 1.5), (7.75, y - 1.5), (7.75, y - 1.7), (6.75, y - 1.7)], closed=True, color=STEEL, width=0.8, fill="light")
    c.path([(11.2, y - 1.8), (12.3, y - 1.8), (12.3, y + 1.8), (11.2, y + 1.8)], closed=True, color="ink", width=1.4, fill=tint("#1F2328", 0.72), layer=FILL)
    c.path([(11.42, y - 1.65), (11.58, y - 1.65), (11.58, y + 1.65), (11.42, y + 1.65)], closed=True, color="ink", width=0.8, fill="#F6F1E7")
    c.path([(11.33, y - 0.17), (11.44, y - 0.17), (11.44, y + 0.17), (11.33, y + 0.17)], closed=True, color=None, fill="#111827")
    for x, words in ((1.55, "tube"), (4.55, "lead with a hole"), (7.25, "crystal"), (11.55, "plate in a dark box")):
        c.text((x, 0.75), STRUT + words)
