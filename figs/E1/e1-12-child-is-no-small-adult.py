"""E1, Chapter 12, fig:pil-child. What belongs to a child's medicine, and what stays away: no numbers."""

from _e1 import page
from _e1_12 import STRUT, block, ellipse, lens, person, rod, tint, union, words
from _e1_label import pack

from chb.figlib import FULL, figure

GREEN, RED = "#0F6868", "#B3471B"


@figure("e1-12-child-is-no-small-adult", size=(FULL, 2.45), kind="drawing",
        alt="Left, with the head: for the child. A pack with the words for children, a measuring syringe with no needle, and a small cup with marks, both from the pack. Right, with the head: not for "
            "the child. A kitchen spoon and a tablet of an adult that is cut in two, each crossed out.")
def child(c):
    page(c, FULL, 2.45)
    person(c, (1.0, 0.45), 0.46, dress="#E8B84A")
    c.rounded_rect(2.1, 0.15, 8.75, 5.35, 0.15, color=GREEN, width=1.2)
    c.rounded_rect(9.0, 0.15, 13.36, 5.35, 0.15, color=RED, width=1.2, )
    words(c, 5.4, 5.75, "asked for, and from the pack", color=GREEN)
    words(c, 11.2, 5.75, "not for the child", color=RED)
    pack(c, 2.35, 1.05, 3.1, 3.5, "Pimsel syrup", ["for children", "of the age", "on the leaflet"], head="", colour="#1D4ED8")
    x = 6.35
    block(c, x - 0.22, 1.7, x + 0.22, 4.0, color="ink", width=0.9, fill="white")
    block(c, x - 0.22, 1.7, x + 0.22, 2.9, color=None, fill=tint("#B45309", 0.5))
    block(c, x - 0.22, 1.7, x + 0.22, 4.0, color="ink", width=0.9)
    block(c, x - 0.08, 1.35, x + 0.08, 1.7, color="ink", width=0.8, fill="white")
    block(c, x - 0.07, 2.9, x + 0.07, 4.55, color="ink", width=0.7, fill="#C9CED6")
    block(c, x - 0.3, 4.55, x + 0.3, 4.67, color="ink", width=0.8, fill="#C9CED6")
    for k in range(7):
        c.segment((x + 0.04, 1.95 + 0.3 * k), (x + 0.22, 1.95 + 0.3 * k), color="ink", width=0.6)
    x = 7.85
    c.path([(x - 0.55, 3.2), (x - 0.42, 1.7), (x + 0.42, 1.7), (x + 0.55, 3.2)], color="ink", width=1.0)
    for k in range(4):
        c.segment((x + 0.2, 2.0 + 0.28 * k), (x + 0.44 + 0.024 * k, 2.0 + 0.28 * k), color="ink", width=0.6)
    words(c, 7.1, 0.95, "marks in")
    words(c, 7.1, 0.53, "millilitres")
    union(c, [ellipse((10.05, 3.55), 0.42, 0.62), rod((10.05, 1.65), 90, 1.6, 0.09)], "#C9CED6")
    m = (12.1, 2.9)
    c.path(lens((m[0], m[1]), 1.5, 0.8), closed=True, color="ink", width=0.9, fill="white")
    c.path([(m[0] - 0.05, 3.5), (m[0] + 0.05, 2.3)], color="white", width=4)
    c.path([(m[0] - 0.13, 3.38), (m[0] - 0.03, 2.42)], color="ink", width=0.8)
    c.path([(m[0] + 0.03, 3.38), (m[0] + 0.13, 2.42)], color="ink", width=0.8)
    for x0, x1, y0, y1 in ((9.5, 10.6, 1.7, 4.1), (11.3, 12.9, 2.2, 3.6)):
        c.segment((x0, y0), (x1, y1), color=RED, width=2.0)
        c.segment((x0, y1), (x1, y0), color=RED, width=2.0)
    for x, a, b in ((10.05, "kitchen", "spoon"), (12.1, "a part of an", "adult's tablet")):
        c.text((x, 0.95), STRUT + a, pos="center", gap=0)
        c.text((x, 0.53), STRUT + b, pos="center", gap=0)
