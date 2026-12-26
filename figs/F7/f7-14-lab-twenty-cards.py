"""F7, Chapter 14, fig:flx-lab. The model of clay, the first cards in columns, and the paper cone."""

import math

from _f7_14 import FAR, FORMS, TURN, model, name, page, places_of, ring

from chb.figlib import FULL, figure

CLAY, SMALL = "#C9A27E", "#A7C4A0"


def ring2(n):
    """The points of a circle of radius 1, against the clock from the right."""
    return [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("f7-14-lab-twenty-cards", size=(FULL, 3.0), kind="drawing",
        alt="Left: a model of one large ball of clay and five small ones on toothpicks, with 1 at the top, 2 at the bottom, and 3, 4 and 5 round the middle. Middle: cards in columns. The first column holds 12 plus, the second three cards, the third six cards. Right: a flat paper cone with its tip up, an arrow down, and the same cone with its tip down.")
def lab(c):
    page(c, FULL, 3.0)
    at = [(0, 0, 0), (0, 0, 1.6), (0, 0, -1.6), *ring(1.6, 0, 0)]
    order = places_of("12+")
    model(c, (24, 16, 1.2, (2.35, 4.2)), at, [(0, k) for k in range(1, 6)], ("", *order), (CLAY, *(SMALL,) * 5), 0.33)
    c.circle((2.35, 4.2), 0.55, fill=CLAY, color="ink", width=1.0)
    c.text((2.35, 1.45), "the model: 12+", size="small")
    for d in range(3):
        col = sorted(f for f in FORMS if FAR[f] == d)
        x = 5.55 + 1.25 * d
        c.text((x, 1.45), str(d), size="small", color=TURN)
        for k, f in enumerate(col):
            y = 4.3 + 0.82 * ((len(col) - 1) / 2 - k)
            c.rounded_rect(x - 0.5, y - 0.33, x + 0.5, y + 0.33, 0.06, color="ink", width=0.9, fill="white")
            c.text((x, y), name(f), size="small")
    c.text((9.0, 4.3), "...")
    c.text((6.8, 0.75), "how many steps", size="small", color=TURN)
    for y, s in ((5.35, 1), (3.1, -1)):
        x, tip = 11.5, 0.75 * s
        rim = [(x + 1.45 * a, y + 0.36 * b) for a, b in ring2(48)]
        c.path(rim, closed=True, color="ink", fill="#F3F4F6" if s > 0 else "#E2E8F0", width=1.1)
        if s > 0:
            c.path([(x - 1.42, y + 0.08), (x, y + tip), (x + 1.42, y + 0.08), *[(x + 1.45 * a, y + 0.36 * b) for a, b in ring2(48)[25:48][::-1]]], closed=True, color="ink", fill="#FAFAF9", width=1.1)
            c.segment((x, y + tip), (x + 0.45, y - 0.34), width=0.9)
        else:
            c.path([(x - 1.42, y - 0.08), (x, y + tip), (x + 1.42, y - 0.08)], color="ink", fill="#F3F4F6", width=1.1)
            c.path(rim, closed=True, color="ink", fill="#E2E8F0", width=1.1)
            c.segment((x, y - 0.12), (x + 0.45, y - 0.34), width=0.9)
    c.arrow((11.5, 7.1), (11.5, 6.35), color=TURN, width=2.0)
    c.text((11.5, 1.45), "the paper umbrella", size="small")

