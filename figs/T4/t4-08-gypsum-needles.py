"""T4, Chapter 8: the gypsum from the filter, larger at each step"""

from _t4_08 import ACID_INK, BACK, CALCIUM, GREY, ground, GYPSUM_INK, heap, math, page, panel, PHOSPHATE_INK, SALT_INK, says, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-08-gypsum-needles", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three pictures, each a part of the one before. A heap. A handful of it: many small needles that lie across each other, with blue water between them. One needle: a crystal with rows of calcium and sulfate ions and water, in one place a phosphate stands in place of a sulfate, and outside in the water swim hydrogen ions and phosphate.")
def f(c):
    page(c, FULL, H)
    for k, (head, ink) in enumerate((("the heap", GREY), ("between the needles", SALT_INK), ("one needle", GYPSUM_INK))):
        x = 0.2 + 4.45 * k
        panel(c, x, 0.8, x + 4.15, 5.55, ink, k=0.9 if k == 1 else 0.96)
        words(c, x + 2.07, 5.95, head)
    heap(c, 0.4, 4.15, 1.6, 2.5, slope=0.6)
    ground(c, 0.3, 4.25, 1.6)
    c.circle((2.5, 2.7), 0.18, color="ink", width=1.2)
    c.segment((2.68, 2.75), (4.65, 5.3), color="ink", width=0.6, dash="dashed")
    c.segment((2.68, 2.65), (4.65, 1.0), color="ink", width=0.6, dash="dashed")
    for i in range(26):
        a = math.radians((i * 67) % 180)
        x, y = 5.35 + (i * 0.83) % 2.75, 1.45 + (i * 1.37) % 3.45
        d, e = 0.5 * math.cos(a), 0.5 * math.sin(a)
        u, v = -0.07 * math.sin(a), 0.07 * math.cos(a)
        c.polygon([(x - d + u, y - e + v), (x + d + u, y + e + v), (x + 1.15 * d, y + 1.15 * e), (x + d - u, y + e - v), (x - d - u, y - e - v), (x - 1.15 * d, y - 1.15 * e)], fill="#ffffff", color=GYPSUM_INK, width=0.9)
    c.circle((7.0, 3.1), 0.2, color="ink", width=1.2)
    c.segment((7.2, 3.15), (9.1, 5.3), color="ink", width=0.6, dash="dashed")
    c.segment((7.2, 3.05), (9.1, 1.0), color="ink", width=0.6, dash="dashed")
    c.polygon([(9.15, 0.85), (13.2, 0.85), (13.2, 2.35), (9.15, 2.35)], fill=tint(SALT_INK, 0.85), color=None)
    for i in range(8):
        for j in range(5):
            x, y = 9.5 + 0.48 * i, 2.75 + 0.48 * j
            calcium = (i + j) % 2 == 0
            odd = (i, j) == (3, 4)
            c.circle((x, y), 0.2, fill=CALCIUM if calcium else PHOSPHATE_INK if odd else "#E2B93B", color="ink", width=0.5)
    for x, y in ((9.7, 1.8), (10.9, 1.25), (12.1, 1.75)):
        c.circle((x, y), 0.2, fill=PHOSPHATE_INK, color="ink", width=0.5)
    for x, y in ((10.2, 1.35), (10.4, 2.0), (11.45, 1.9), (11.6, 1.2), (12.6, 1.3), (12.8, 1.95)):
        c.text((x, y), r"$\mathrm{H^+}$", pos="center", color=ACID_INK, gap=0)
    words(c, 11.27, 5.2, "a phosphate sits in the row", colour=PHOSPHATE_INK)
    c.segment((10.94, 4.98), (10.94, 4.84), color=PHOSPHATE_INK, width=0.8)
    words(c, 6.72, 0.4, "acid water stays between them", colour=SALT_INK)
    says(c, 13.3, 0.35, "drawn")
