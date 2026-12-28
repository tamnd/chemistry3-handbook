"""T2, Introduction, fig:t2-three-parts-one-sheet. The three parts of the book, with the thing that opens each chapter."""

import math

from _t2 import GREY, HEAT, MOLECULES, MOMENTUM, STILL, SUGAR, WATER, page, tint, words
from _t2_00 import PARTS

from chb.figlib import FULL, figure

THINGS = {1: "a cup", 2: "a spoon", 3: "an oven door", 4: "a drop", 5: "a pot", 6: "a tap", 7: "milk", 8: "a bucket", 9: "a tower", 10: "a drink",
          11: "sugar", 12: "the sea"}
INK = (MOMENTUM, STILL, MOLECULES)


def cup(c, x, y, wide=0.62, fill=WATER):
    c.polygon([(x - 0.4 * wide, y - 0.3), (x + 0.4 * wide, y - 0.3), (x + 0.46 * wide, y + 0.12), (x - 0.46 * wide, y + 0.12)], fill=tint(fill, 0.7), color=None)
    c.path([(x - 0.5 * wide, y + 0.32), (x - 0.4 * wide, y - 0.3), (x + 0.4 * wide, y - 0.3), (x + 0.5 * wide, y + 0.32)], color="ink", width=1.1)


def thing(c, n, x, y):
    """The thing of Chapter n, about 0.9 cm wide, with its middle at (x, y)."""
    if n == 1:
        cup(c, x, y)
        c.polygon([(x - 0.12, y - 0.29), (x + 0.1, y - 0.29), (x + 0.1, y - 0.09), (x - 0.12, y - 0.09)], fill="white", color=SUGAR, width=0.9)
        c.segment((x + 0.05, y + 0.05), (x + 0.42, y + 0.55), color=GREY, width=1.5)
    elif n == 2:
        c.path([(x - 0.42, y + 0.36), (x + 0.1, y + 0.3)], color=GREY, width=1.8)
        c.path([(x + 0.1, y + 0.3), (x + 0.2, y + 0.18), (x + 0.42, y + 0.18), (x + 0.5, y + 0.3), (x + 0.1, y + 0.3)], color=GREY, width=1.2, closed=True, fill=tint(SUGAR, 0.6))
        c.segment((x + 0.31, y + 0.16), (x + 0.31, y - 0.18), color=SUGAR, width=1.6)
        c.circle((x + 0.31, y - 0.26), 0.09, fill=SUGAR, color=SUGAR, width=0.5)
    elif n == 3:
        c.polygon([(x - 0.42, y - 0.32), (x + 0.42, y - 0.32), (x + 0.42, y + 0.36), (x - 0.42, y + 0.36)], fill="white", color="ink", width=1.1)
        c.polygon([(x - 0.3, y - 0.22), (x + 0.3, y - 0.22), (x + 0.3, y + 0.12), (x - 0.3, y + 0.12)], fill=tint(HEAT, 0.6), color=HEAT, width=0.8)
        c.segment((x - 0.25, y + 0.24), (x + 0.25, y + 0.24), color="ink", width=1.4)
    elif n == 4:
        c.path([(x - 0.5, y + 0.12), (x, y + 0.42), (x + 0.5, y + 0.2), (x, y + 0.08), (x - 0.5, y + 0.12)], color=MOLECULES, width=1.0, closed=True, fill=tint(MOLECULES, 0.7))
        c.circle((x + 0.05, y - 0.12), 0.16, fill=tint(WATER, 0.5), color=WATER, width=1.0)
    elif n == 5:
        c.polygon([(x - 0.4, y - 0.25), (x + 0.4, y - 0.25), (x + 0.4, y + 0.25), (x - 0.4, y + 0.25)], fill=tint(GREY, 0.7), color="ink", width=1.1)
        c.segment((x - 0.52, y + 0.12), (x - 0.4, y + 0.12), color="ink", width=1.6)
        c.segment((x + 0.4, y + 0.12), (x + 0.52, y + 0.12), color="ink", width=1.6)
        for i in (-0.2, 0.0, 0.2):
            c.path([(x + i - 0.05, y - 0.42), (x + i, y - 0.3), (x + i + 0.05, y - 0.42)], color=HEAT, width=1.1)
    elif n == 6:
        c.path([(x - 0.42, y + 0.16), (x + 0.2, y + 0.16), (x + 0.2, y - 0.06)], color=GREY, width=3.0)
        c.segment((x - 0.1, y + 0.16), (x - 0.1, y + 0.4), color=GREY, width=1.6)
        c.segment((x - 0.25, y + 0.4), (x + 0.05, y + 0.4), color=GREY, width=1.8)
        c.segment((x + 0.2, y - 0.1), (x + 0.2, y - 0.42), color=WATER, width=1.8)
    elif n == 7:
        for i in range(5):
            a = x - 0.36 + 0.18 * i
            c.segment((a, y - 0.32), (a, y + 0.36), color=GREY, width=1.3)
            if i < 4:
                c.polygon([(a + 0.03, y - 0.3), (a + 0.15, y - 0.3), (a + 0.15, y + 0.34), (a + 0.03, y + 0.34)], fill=tint((HEAT, WATER)[i % 2], 0.55), color=None)
    elif n == 8:
        c.polygon([(x - 0.3, y - 0.34), (x + 0.3, y - 0.34), (x + 0.4, y + 0.14), (x - 0.4, y + 0.14)], fill=tint(WATER, 0.7), color="ink", width=1.1)
        c.path([(x + 0.4 * math.cos(t * math.pi / 12), y + 0.14 + 0.3 * math.sin(t * math.pi / 12)) for t in range(13)], color="ink", width=0.9)
    elif n == 9:
        c.rounded_rect(x - 0.2, y - 0.42, x + 0.2, y + 0.46, 0.12, color="ink", width=1.1, fill=tint(STILL, 0.85))
        for i in range(5):
            c.segment((x - 0.18, y - 0.26 + 0.14 * i), (x + 0.18, y - 0.26 + 0.14 * i), color=STILL, width=0.9)
    elif n == 10:
        c.path([(x - 0.18, y - 0.4), (x + 0.18, y - 0.4), (x + 0.18, y + 0.1), (x + 0.07, y + 0.26), (x + 0.07, y + 0.44), (x - 0.07, y + 0.44), (x - 0.07, y + 0.26), (x - 0.18, y + 0.1)],
               color="ink", width=1.1, closed=True, fill=tint(WATER, 0.75))
        for a, b in ((-0.08, -0.25), (0.06, -0.12), (-0.03, 0.03), (0.09, -0.3)):
            c.circle((x + a, y + b), 0.035, fill="white", color=WATER, width=0.6)
    elif n == 11:
        c.path([(x - 0.34, y - 0.4), (x + 0.34, y - 0.4), (x + 0.38, y + 0.12), (x + 0.12, y + 0.26), (x + 0.2, y + 0.42), (x - 0.2, y + 0.42), (x - 0.12, y + 0.26), (x - 0.38, y + 0.12)],
               color=STILL, width=1.1, closed=True, fill=tint(STILL, 0.8))
        c.segment((x - 0.12, y + 0.26), (x + 0.12, y + 0.26), color=STILL, width=1.6)
    else:
        for i in range(3):
            c.path([(x - 0.46 + 0.92 * s / 24, y + 0.2 - 0.22 * i + 0.06 * math.sin(s * math.pi / 4)) for s in range(25)], color=WATER, width=1.3)


@figure("t2-00-three-parts", size=(FULL, 2.6), kind="map",
        alt="Three bands from above to below. What crosses, and how fast: a cup, a spoon, an oven door, a drop and a pot for Chapters 1 to 5. "
            "How large must it be: a tap and milk between plates for Chapters 6 and 7. How do you part what is mixed: a bucket, a tower, "
            "a drink, sugar and the sea for Chapters 8 to 12.")
def views(c):
    page(c, FULL, 2.6)
    for k, ((title, chapters), ink) in enumerate(zip(PARTS, INK, strict=True)):
        y = 4.55 - 2.15 * k
        c.rounded_rect(0.1, y - 0.05, 13.36, y + 1.95, 0.14, color=ink, width=1.1, fill=tint(ink, 0.94))
        half = {0: ["What crosses,", "and how fast?"], 1: ["How large", "must it be?"], 2: ["How do you part", "what is mixed?"]}[k]
        assert " ".join(half) == title
        words(c, 0.35, y + 1.45, "Part " + "I" * (k + 1), pos="right", colour=ink, gap=0)
        words(c, 0.35, y + 0.72, half, pos="right", gap=0)
        for j, n in enumerate(chapters):
            x = 4.35 + 1.95 * j
            c.circle((x - 0.68, y + 1.62), 0.2, fill=ink, color=ink, width=0.5)
            c.text((x - 0.68, y + 1.62), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
            thing(c, n, x, y + 1.08)
            words(c, x, y + 0.25, THINGS[n])
