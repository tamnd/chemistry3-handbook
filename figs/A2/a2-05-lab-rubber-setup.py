"""A2, Chapter 5, fig:ifr-lab-rubber. The bag on the band behind a chair, seen from the side. One centimetre of the room is 0.078 cm of the figure."""

from _a2_05 import FULL, GREY, INFRARED, page, text, tint

from chb.figlib import figure

H, U = 3.5, 0.078
BAR, FLOOR, CUSHION, HAND = (41, 90), 0.75, 10, 10                          # centimetres of the room


@figure("a2-05-lab-rubber-setup", size=(FULL, H), kind="drawing",
        alt="A chair from the side. A rubber band hangs on the top bar of its back, then a cord, then a small bag with beans, a hand's width above a cushion on the floor. A ruler stands upright between the bag and the chair. A phone stands on a stack of books one metre away at the right and looks at the bag. Glasses are drawn with the words: both people wear them.")
def setup(c):
    page(c, FULL, H)
    at = lambda x, y: (0.5 + U * x, FLOOR + U * y)
    box = lambda x0, x1, y0, y1, k=0.7, **kw: c.polygon([at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)], color="ink", width=0.8, fill=tint(GREY, k), **kw)
    c.segment(at(-3, 0), at(160, 0), width=1.0)
    c.polygon([at(29, 44), at(33, 44), at(43, 91), at(39, 91)], color="ink", width=0.8, fill=tint(GREY, 0.6))         # the back
    for x in (0, 29):
        box(x, x + 4, 0, 42, 0.6)
    box(-1, 34, 42, 46, 0.45)
    c.circle(at(*BAR), 0.15, n=40, color="ink", fill=GREY, width=0.8)
    x, low = BAR[0] + 1.5, CUSHION + HAND
    c.path([at(x - 1.5, 92), at(x, 91), at(x + 0.6, 88), at(x + 0.5, 78), at(x, 77), at(x - 0.5, 78), at(x - 1, 88)], color=INFRARED, width=1.8)
    c.segment(at(x, 77), at(x, low + 8), width=0.8)
    c.path([at(x, low + 8.5), at(x - 1.5, low + 7), at(x - 4, low + 4), at(x - 3.6, low + 0.8), at(x - 2, low), at(x + 2, low), at(x + 3.6, low + 0.8), at(x + 4, low + 4), at(x + 1.5, low + 7), at(x, low + 8.5)],
           color="ink", width=1.0, fill="white")
    for a, b in ((-2.4, 1.3), (-0.8, 1.2), (0.9, 1.3), (2.5, 1.4), (-1.6, 2.7), (0.1, 2.7), (1.8, 2.8)):
        c.circle(at(x + a, low + b), 0.055, n=20, color="ink", fill="ink", width=0.3)
    c.path([at(x - 5, 1), at(x - 5.8, 5), at(x - 4.6, 9.4), at(x, CUSHION), at(x + 14, 9.4), at(x + 15.8, 5), at(x + 15, 1), at(x - 5, 1)], color="ink", width=0.8, fill=tint(INFRARED, 0.85))
    ruler = x - 7.2
    box(ruler - 0.8, ruler + 0.8, 0, 40, 0.95)
    for k in range(2, 40, 2):
        c.segment(at(ruler + 0.8, k), at(ruler + (-0.5 if k % 10 == 0 else 0.1), k), width=0.5)
    c.arrow(at(x + 6, low), at(x + 6, CUSHION), width=0.8)
    c.arrow(at(x + 6, CUSHION), at(x + 6, low), width=0.8)
    text(c, *at(x + 7.5, low - 4.6), "a hand's width", pos="right", gap=0)
    phone = x + 100
    for k, (a, b) in enumerate(((-7, 12), (-6, 13), (-8, 11), (-7, 12))):
        box(phone + a, phone + b, 4.5 * k, 4.5 * (k + 1), 0.6 + 0.1 * (k % 3))
    box(phone - 0.7, phone + 0.7, 18, 32, 0.1)
    box(phone + 0.7, phone + 6, 18, 22, 0.75)
    for y in (low - 2, low + 12):
        c.segment(at(phone - 1, 26), at(x + 7, y + 2 if y < low else y), color=GREY, width=0.7, dash="dashed")
    c.arrow(at(x + 40, 46), at(x, 46), width=0.7)
    c.arrow(at(x + 60, 46), at(phone, 46), width=0.7)
    text(c, *at(x + 50, 46), "1 metre")
    for y, words in ((84, "rubber band"), (62, "cord"), (low + 17, "bag with beans")):
        text(c, *at(x + 3, y), words, pos="right", gap=0, color=INFRARED if y == 84 else "ink")
    text(c, *at(x + 18, 4.5), "cushion", pos="right", gap=0)
    text(c, *at(27.5, 34), "ruler", pos="left", gap=0)
    text(c, *at(phone, 37), "phone")
    text(c, *at(phone - 10, 8), "books", pos="left", gap=0)
    gx, gy = at(96, 84)
    for s in (-0.42, 0.42):
        c.path([(gx + s - 0.33, gy + 0.2), (gx + s + 0.33, gy + 0.2), (gx + s + 0.28, gy - 0.2), (gx + s - 0.28, gy - 0.2), (gx + s - 0.33, gy + 0.2)], color="ink", width=1.4)
    c.segment((gx - 0.1, gy + 0.12), (gx + 0.1, gy + 0.12), width=1.4)
    text(c, gx + 1.05, gy + 0.22, "both people wear", pos="right", gap=0)
    text(c, gx + 1.05, gy - 0.22, "safety glasses", pos="right", gap=0)
