"""F2, Chapter 12, fig:nbk-photo. The same dish on two photographs, drawn: one says nothing, the other one can be used."""

import math

from _f2_12 import ASK, INK, OK, STEEL, WOOD, hand, said

from chb.figlib import FULL, figure, tint

HIGH = 4.3


def heap(c, x, y, r):
    pts = [(x + r * math.cos(2 * math.pi * i / 40) * (1 + 0.05 * math.sin(3.1 * i)), y + 0.55 * r * math.sin(2 * math.pi * i / 40) * (1 + 0.06 * math.cos(2.3 * i))) for i in range(40)]
    c.path(pts, closed=True, fill="white", color=tint(STEEL, 0.4), width=0.7)
    for i in range(26):
        a, d = 2.4 * i, 0.85 * r * math.sqrt((i + 0.5) / 26)
        u, v = x + d * math.cos(a), y + 0.55 * d * math.sin(a)
        c.polygon([(u - 0.045, v - 0.045), (u + 0.045, v - 0.045), (u + 0.045, v + 0.045), (u - 0.045, v + 0.045)], fill="white", color=tint(STEEL, 0.35), width=0.4)


@figure("f2-12-photo-is-not-enough", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Two drawn photographs of a white heap in a dish. On the first there is nothing else, and three questions stand below: what, when, how large? On the second a ruler lies beside "
            "the dish, and a card says: p. 23, 17 April 2026, salt. Below stands: the page number leads back to the book.")
def photo(c):
    c.view(0, 13.46, 0, HIGH)
    for x0, good in ((0.1, False), (6.95, True)):
        c.polygon([(x0, 0.75), (x0 + 6.35, 0.75), (x0 + 6.35, HIGH - 0.05), (x0, HIGH - 0.05)], fill=tint(WOOD, 0.55), color="ink", width=1.0)
        x, y = x0 + (2.0 if good else 3.2), 2.75
        c.path([(x + 1.5 * math.cos(t), y + 0.95 * math.sin(t)) for t in [i * math.pi / 30 for i in range(60)]], closed=True, fill=tint(STEEL, 0.8), color=STEEL, width=1.0)
        heap(c, x, y, 0.95)
        if good:
            c.polygon([(x0 + 0.4, 1.0), (x0 + 4.35, 1.0), (x0 + 4.35, 1.5), (x0 + 0.4, 1.5)], fill="#F3E7B8", width=0.8)
            for i in range(0, 13):  # half centimetres; the dish is 3.0 wide in the drawing and 6 cm on the ruler
                u = x0 + 0.5 + 0.25 * i
                c.segment((u, 1.5), (u, 1.5 - (0.2 if i % 2 == 0 else 0.1)), width=0.5)
            for i in range(7):
                said(c, x0 + 0.5 + 0.5 * i + (0.02 if i == 0 else 0), 1.15, str(i), pos="center", size="scriptsize")
            said(c, x0 + 3.95, 1.15, "cm", pos="center", size="scriptsize")
            c.polygon([(x0 + 4.1, 1.9), (x0 + 6.15, 1.9), (x0 + 6.15, 3.5), (x0 + 4.1, 3.5)], fill="white", width=0.8)
            for i, s in enumerate(("p. 23", "17 April 2026", "salt")):
                hand(c, x0 + 4.2, 3.2 - 0.48 * i, s, color=INK)
        said(c, x0 + 3.17, 0.38, "The page number leads back to the book." if good else "What is it? When was it? How large?", pos="center", color=OK if good else ASK)
