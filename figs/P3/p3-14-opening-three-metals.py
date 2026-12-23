"""P3, Chapter 14, fig:cou-opening. A pot, a key and a sheet of foil with the oldest dates of their metals."""

from _p3_14 import FULL, GREY, figure, math, oval, page, tint, words

H = 2.7
COPPER, IRON, FOIL = "#B45309", "#4B5563", "#94A3B8"


@figure("p3-14-opening-three-metals", size=(FULL, H), kind="drawing",
        alt="On a table stand a round copper pot with two handles, an iron key with a ring and two teeth, and a crumpled sheet of aluminium foil. Under them: copper, about 5000 BC; iron, after 2000 BC; aluminium, cheap from 1886.")
def metals(c):
    page(c, FULL, H)
    c.path([(0.1, 1.75), (13.3, 1.75), (13.3, 2.05), (0.1, 2.05)], closed=True, color="#A16207", fill=tint("#A16207", 0.75), width=0.8)
    # the pot: a belly, a neck, a lip and two handles
    side = [(1.35, 0.0), (1.75, 0.5), (1.9, 1.1), (1.75, 1.75), (1.3, 2.25), (1.05, 2.6), (1.1, 2.95), (1.35, 3.2)]
    x0, y0 = 2.6, 2.05
    for s in (-1, 1):
        c.path([(x0 + s * (1.75 + 0.5 * math.sin(math.pi * k / 12)), y0 + 1.75 - 1.05 * k / 12) for k in range(13)], color=COPPER, width=3.0)
    c.path([(x0 - a, y0 + b) for a, b in side] + [(x0 + a, y0 + b) for a, b in reversed(side)], closed=True, color=COPPER, fill=tint(COPPER, 0.4), width=1.4)
    oval(c, (x0, y0 + 3.2), 1.35, 0.2, COPPER, tint(COPPER, 0.1), 1.4)
    c.path([(x0 - 1.35, y0 + 0.75), (x0 - 1.5, y0 + 1.2), (x0 - 1.35, y0 + 1.65)], color=tint(COPPER, 0.85), width=2.4)
    # the key lies on the table and leans on nothing: ring, shaft, teeth
    kx, ky = 5.6, 2.55
    c.circle((kx, ky + 0.25), 0.72, color=IRON, fill=tint(IRON, 0.35), width=1.2)
    c.circle((kx, ky + 0.25), 0.42, color=IRON, fill="white", width=1.2)
    c.path([(kx + 0.7, ky + 0.1), (kx + 3.0, ky + 0.1), (kx + 3.0, ky - 0.48), (kx + 2.72, ky - 0.48), (kx + 2.72, ky - 0.2), (kx + 2.5, ky - 0.2), (kx + 2.5, ky - 0.48),
            (kx + 2.2, ky - 0.48), (kx + 2.2, ky + 0.1)], color=IRON, width=1.2)
    c.path([(kx + 0.7, ky + 0.1), (kx + 3.05, ky + 0.1), (kx + 3.05, ky + 0.4), (kx + 0.7, ky + 0.4)], closed=True, color=IRON, fill=tint(IRON, 0.35), width=1.2)
    c.path([(kx + 2.2, ky + 0.1), (kx + 2.2, ky - 0.48), (kx + 2.5, ky - 0.48), (kx + 2.5, ky - 0.2), (kx + 2.72, ky - 0.2), (kx + 2.72, ky - 0.48), (kx + 3.0, ky - 0.48), (kx + 3.0, ky + 0.1)],
           closed=True, color=IRON, fill=tint(IRON, 0.35), width=1.2)
    # the foil: an edge that is not straight, and folds
    edge = [(9.6, 2.1), (9.9, 3.1), (9.7, 3.9), (10.4, 4.6), (11.2, 4.35), (11.9, 4.75), (12.6, 4.2), (12.9, 3.3), (12.6, 2.6), (12.9, 2.1)]
    c.path(edge, closed=True, color=GREY, fill=tint(FOIL, 0.6), width=1.0)
    for way, shade in ((((9.6, 2.1), (10.7, 3.2), (9.9, 3.1)), 0.35), (((10.4, 4.6), (10.7, 3.2), (11.2, 4.35)), 0.8), (((11.9, 4.75), (11.6, 3.5), (12.6, 4.2)), 0.35),
                       (((10.7, 3.2), (11.6, 3.5), (11.3, 2.1)), 0.85), (((12.9, 3.3), (11.6, 3.5), (12.6, 2.6)), 0.75)):
        c.path(way, closed=True, color=GREY, fill=tint(FOIL, shade), width=0.6)
    for x, metal, date, colour in ((2.6, "copper", "about 5000 BC", COPPER), (7.1, "iron", "after 2000 BC", IRON), (11.3, "aluminium", "cheap from 1886", "#475569")):
        words(c, (x, 1.25), metal, colour=colour)
        words(c, (x, 0.7), date)
