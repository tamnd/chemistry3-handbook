"""T4, Chapter 8: three tries to sell what is left"""

from _t4_08 import dot, GREY, GYPSUM_INK, hook, IRON_INK, page, panel, RIGHT, ROCK_INK, says, tint, water, words, WRONG

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-08-three-tries", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rows. Phosphogypsum under a road: wanted a cheap mass, in the way radium and acid water, today one test with wells. Phosphogypsum in a board: wanted instead of dug gypsum, in the way phosphate, radium and a cleaner rival, today a part of it in China. Iron salt for dirty water: wanted to catch phosphate, nothing in the way, today it is sold.")
def f(c):
    page(c, FULL, H)
    for x, head in ((3.1, "what was wanted"), (6.6, "what stood in the way"), (10.4, "today")):
        words(c, x, 7.0, head, pos="right", colour=GREY)
    rows = ((5.7, GYPSUM_INK, "a cheap mass", ["radium, and water", "that seeps out"], ["one test road", "with wells"], "ring"),
            (3.7, GYPSUM_INK, ["gypsum that", "nobody has to dig"], ["phosphate, radium,", "a cleaner rival"], ["a part of it,", "in China"], "ring"),
            (1.7, IRON_INK, ["to catch phosphate", "in waste water"], "little", "sold", "hook"))
    for k, (y, ink, wanted, against, now, mark) in enumerate(rows):
        panel(c, 0.2, y - 0.85, 13.25, y + 0.85, ink, k=0.93)
        words(c, 3.1, y, wanted, pos="right")
        words(c, 6.6, y, against, pos="right", colour=WRONG if mark == "ring" else GREY)
        words(c, 10.4, y, now, pos="right")
        if mark == "hook":
            hook(c, 12.75, y, 0.22)
        else:
            c.circle((12.75, y), 0.2, color=GREY, width=1.6)
    y = 5.3
    c.polygon([(0.5, y - 0.2), (0.9, y + 0.15), (2.4, y + 0.15), (2.8, y - 0.2)], fill=tint(GYPSUM_INK, 0.6), color=GYPSUM_INK, width=0.9)
    c.polygon([(0.9, y + 0.15), (0.98, y + 0.4), (2.32, y + 0.4), (2.4, y + 0.15)], fill=tint("#111827", 0.45), color="ink", width=0.9)
    for x in (1.15, 1.55, 1.95):
        c.segment((x, y + 0.28), (x + 0.2, y + 0.28), color="#ffffff", width=1.2)
    c.polygon([(1.05, 3.05), (2.25, 3.05), (2.25, 4.35), (1.05, 4.35)], fill=tint(GYPSUM_INK, 0.75), color=GYPSUM_INK, width=1.0)
    c.polygon([(2.25, 3.05), (2.4, 3.15), (2.4, 4.45), (2.25, 4.35)], fill=tint(ROCK_INK, 0.5), color=GYPSUM_INK, width=0.8)
    c.polygon([(1.05, 4.35), (2.25, 4.35), (2.4, 4.45), (1.2, 4.45)], fill=tint(ROCK_INK, 0.5), color=GYPSUM_INK, width=0.8)
    water(c, 0.7, 1.05, 2.6, 1.85)
    c.path([(0.7, 2.2), (0.7, 1.05), (2.6, 1.05), (2.6, 2.2)], color="ink", width=1.4)
    for x, yy in ((1.0, 1.25), (1.3, 1.5), (1.65, 1.2), (2.0, 1.45), (2.3, 1.25), (1.8, 1.65)):
        c.circle((x, yy), 0.09, fill=IRON_INK, color=None)
    says(c, 13.3, 0.35, "drawn")
