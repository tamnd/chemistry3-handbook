"""E1, Chapter 12, fig:pil-a-child-asks. A man, a tablet, a child with a question, and two arrows to choose from."""

from _e1 import page
from _e1_12 import ACTIVE, SKIN, block, ellipse, glass, person, tablet, tint, union, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-12-a-child-asks", size=(FULL, 2.9), kind="story",
        alt="Left: the head and chest of a man, with a mark on his forehead. From his mouth one arrow, A, goes up to the forehead, and one, B, goes down "
            "to the stomach. Middle: the tablet in his open hand, and a table with a glass of water. Right: a small girl who asks: How does the tablet know that it must go to "
            "your head?")
def child_asks(c):
    page(c, FULL, 2.9)
    x = 2.9
    trunk = [(x - 2.3, 0.05), (x + 2.3, 0.05), (x + 2.25, 2.7), (x + 1.75, 3.25), (x + 0.6, 3.55), (x - 0.6, 3.55), (x - 1.75, 3.25), (x - 2.25, 2.7)]
    union(c, [ellipse((x, 5.35), 1.15, 1.5), [(x - 0.5, 4.3), (x + 0.5, 4.3), (x + 0.62, 3.4), (x - 0.62, 3.4)], trunk], SKIN, "muted", 0.9)
    c.path([(x - 2.3, 0.05), (x + 2.3, 0.05), (x + 2.25, 2.7), (x + 1.75, 3.25), (x + 0.75, 3.5), (x, 2.85), (x - 0.75, 3.5), (x - 1.75, 3.25), (x - 2.25, 2.7)],
           closed=True, color="muted", width=0.9, fill="#BFD0E3")
    for m in (-1, 1):                                                                       # the face
        c.circle((x + 0.42 * m, 5.5), 0.06, fill="ink", color="ink")
        c.path(ellipse((x + 0.42 * m, 5.72), 0.2, 0.09, 20, 160), color="ink", width=0.8)
        for k in (-1, 0, 1):
            c.segment((x + 0.18 * k + 0.0, 6.3 + 0.0), (x + 0.42 * k, 6.62 - 0.08 * abs(k)), color=ACTIVE, width=1.1)
    c.path(ellipse((x, 4.62), 0.26, 0.1, 180, 360), color="ink", width=1.0)
    bag = ellipse((x + 0.55, 1.45), 0.62, 0.85)
    c.path(bag, closed=True, color="ink", width=0.8, fill="#E9B8A6")
    c.path([(x + 0.1, 3.4), (x + 0.1, 2.5), (x + 0.42, 2.2)], color="ink", width=0.7)
    c.arrow((x + 0.72, 4.75), (x + 0.6, 6.05), color=ACTIVE, width=1.8)
    words(c, x + 0.86, 5.15, "A", color=ACTIVE)
    c.arrow((x - 0.32, 4.35), (x + 0.38, 1.9), color=ACTIVE, width=1.8)
    words(c, x - 0.45, 3.0, "B", color=ACTIVE)
    c.text((x + 1.4, 6.35), "the headache", pos="right", color="mutedtext", gap=0)
    c.text((x + 0.55, 0.35), "stomach", pos="center", gap=0)
    block(c, 5.8, 1.55, 8.9, 1.75, color="ink", width=0.8, fill="#C8A46E")                    # the table
    for q in (6.05, 8.5):
        block(c, q, 0.1, q + 0.15, 1.55, color="ink", width=0.7, fill="#C8A46E")
    glass(c, 7.55, 1.75, 1.0, 1.7, 1.25)
    c.path([(4.75, 1.55), (5.05, 2.05), (5.95, 2.92), (6.2, 2.6), (5.3, 1.45)], closed=True, color="muted", width=0.9, fill="#BFD0E3")   # his arm
    c.path(ellipse((6.5, 2.83), 0.52, 0.17), closed=True, color="muted", width=0.9, fill=SKIN)
    tablet(c, (6.55, 3.14), 0.7, 0.32)
    person(c, (10.9, 0.1), 0.47, dress="#E8B84A")
    c.circle((10.78, 3.52), 0.03, fill="ink", color="ink")
    c.circle((11.02, 3.52), 0.03, fill="ink", color="ink")
    c.path(ellipse((10.9, 3.3), 0.07, 0.05), closed=True, color="ink", width=0.6, fill=ACTIVE)
    for m in (-1, 1):
        c.path([(10.9 + 0.27 * m, 3.72), (10.9 + 0.5 * m, 3.5), (10.9 + 0.42 * m, 3.2)], color="#7A5230", width=2.4)
    c.path(ellipse((10.9, 3.6), 0.31, 0.24, 15, 165), color="#7A5230", width=2.6)
    c.rounded_rect(7.6, 4.75, 13.2, 6.9, 0.25, color="ink", width=0.9, fill="white")
    c.path([(10.5, 4.75), (10.75, 4.1), (11.0, 4.75)], color="ink", width=0.9, fill="white")
    c.segment((10.52, 4.75), (10.98, 4.75), color="white", width=1.6)
    for k, t in enumerate(("How does the tablet", "know that it must go", "to your head?")):
        c.text((10.4, 6.4 - 0.55 * k), t, pos="center", size="normalsize")
    assert tint(ACTIVE, 0.5)
