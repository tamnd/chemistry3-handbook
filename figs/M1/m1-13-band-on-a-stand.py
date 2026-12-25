"""M1, Chapter 13, fig:hrd-band-on-a-stand. The chair, the band, the ruler, the bag and the cushion of the lab."""

from _m1_13 import GREY, TWO, bag, loop, page, words

from chb.figlib import FULL, figure


WOOD, WOOD_EDGE = "#E7CFA9", "#7C4A12"
BOOKS = (("#BFD3F2", 2.5), ("#F2C6C6", 2.2), ("#C9E4CF", 2.4))


def bar(c, x0, y0, x1, y1, fill=WOOD, edge=WOOD_EDGE):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=1.0)


@figure("m1-13-band-on-a-stand", size=(FULL, 3.5), kind="apparatus",
        alt="A chair from the side with books on its seat. A rubber band hangs from the top bar of the back, on the side away from the seat. A bag of paper hangs from the band by a cord, a little above a cushion. "
            "A ruler stands upright beside the band.")
def stand(c):
    page(c, FULL, 3.5)
    bar(c, 2.0, 0.4, 2.3, 3.0)
    bar(c, 5.4, 0.4, 5.75, 8.0)
    bar(c, 1.8, 3.0, 5.75, 3.35)
    bar(c, 5.3, 7.75, 7.3, 8.05)
    y = 3.35
    for fill, w in BOOKS:
        bar(c, 3.55 - w / 2, y, 3.55 + w / 2, y + 0.42, fill, "#475569")
        y += 0.42
    c.segment((0.5, 0.4), (13.0, 0.4), color="ink", width=1.0)
    x = 6.75
    loop(c, x, 6.75, 0.16, 1.33, TWO, 2.2)
    c.path([(x - 0.75, 3.1), (x, 5.42), (x + 0.75, 3.1)], color="#475569", width=1.0)
    c.polygon([(x - 0.75, 1.55), (x + 0.75, 1.55), (x + 0.75, 3.1), (x - 0.75, 3.1)], fill="#F3E4C8", color="#8A5A1F", width=1.2)
    for k in range(3):
        c.polygon([(x - 0.5 + 0.35 * k, 1.65), (x - 0.25 + 0.35 * k, 1.65), (x - 0.25 + 0.35 * k, 3.3), (x - 0.5 + 0.35 * k, 3.3)], fill="#FFFFFF", color="#94A3B8", width=0.8)
    c.rounded_rect(x - 1.0, 0.42, x + 1.35, 1.0, 0.2, fill="#D5DDEA", color="#475569", width=1.0)
    bar(c, 7.65, 5.0, 8.05, 8.05, "#FDF3C4", "#A16207")
    for k in range(25):
        q = 8.02 - 0.12 * k
        c.segment((7.65, q), (7.65 + (0.22 if k % 5 == 0 else 0.12), q), color="#7C4A12", width=0.6)
    for t, p, q, y in (("band round the top bar", 7.5, (6.88, 8.15), 8.5), ("ruler, zero at the top", 8.9, (8.1, 6.3), 6.3), ("bag with the packets of paper", 8.9, (7.55, 2.6), 2.6),
                       ("cushion, a few centimetres below", 8.35, (8.12, 0.8), 0.95)):
        c.segment((p - 0.08, y), q, color=GREY, width=0.7)
        words(c, p, y, t, pos="right")
    words(c, 3.55, 5.05, "books on the seat")
