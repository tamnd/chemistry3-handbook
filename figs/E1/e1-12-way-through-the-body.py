"""E1, Chapter 12, fig:pil-way. The way of a substance from the mouth through the gut and the liver into the blood, and out by the kidney."""

from _e1 import page
from _e1_12 import ACTIVE, SKIN, ellipse, hashed, person, tint, words
from _e1_ideas import box, link

from chb.figlib import FULL, figure

BLOOD = "#BE123C"


@figure("e1-12-way-through-the-body", size=(FULL, 3.6), kind="drawing",
        alt="Left: a person with stomach, gut, liver, heart and kidney, numbered 1 to 5. Right: a chart. 1 stomach, the tablet falls apart. 2 small intestine, molecules pass the "
            "wall. 3 liver, a part is changed. 4 heart, and then all parts of the body. 5 kidney, into the urine. An arrow goes from all parts of the body back to the heart.")
def way(c):
    page(c, FULL, 3.6)
    at = person(c, (2.3, 0.2), 1.1)
    x, s = 2.3, 1.1
    c.path([at["mouth"], (x + 0.02, 6.6), (x + 0.1, 6.0)], color="ink", width=1.6)
    organs = {"1": (ellipse((x + 0.28, 5.62), 0.36, 0.42), "#E9B8A6"), "3": (ellipse((x - 0.42, 5.72), 0.46, 0.32), "#A9574A"),
              "4": (ellipse((x + 0.16, 6.42), 0.27, 0.3), BLOOD), "5": (ellipse((x + 0.62, 4.98), 0.15, 0.26), "#8A4B3A")}
    for ring, fill in organs.values():
        c.path(ring, closed=True, color="ink", width=0.7, fill=fill)
    gut = []
    for row in range(5):
        y, m = 4.95 - 0.25 * row, 1 if row % 2 else -1
        gut += [(x - m * 0.36 - 0.07, y), (x + m * 0.36 - 0.07, y)]
        if row < 4:
            gut += ellipse((x + m * 0.36 - 0.07, y - 0.125), 0.125, 0.125, 90, 90 - m * 180, 8)
    c.path(gut, color="ink", width=5.6)
    c.path(gut, color="#EBC4A8", width=4.2)
    for n in range(5):
        c.circle((x + 0.16 + 0.24 * hashed(n, 1), 5.45 + 0.3 * hashed(n, 2)), 0.045, color=None, fill=ACTIVE, n=10)
    marks = {"1": (x + 0.28, 5.62), "2": (x, 4.5), "3": (x - 0.5, 5.75), "4": (x + 0.16, 6.42), "5": (x + 0.62, 4.98)}
    for k, p in marks.items():
        side = -1 if k in "32" else 1
        q = (x + side * 1.95, {"1": 5.75, "2": 4.3, "3": 5.75, "4": 6.75, "5": 4.6}[k])
        c.segment(p, (q[0] - 0.2 * side, q[1]), color="ink", width=0.6)
        c.circle(q, 0.2, color="ink", width=0.8, fill="white")
        c.text(q, k, pos="center")
    w, h, u = 3.6, 1.02, 7.35
    a = box(c, u, 8.5, w, h, ["1  stomach", "the tablet falls apart"])
    b = box(c, u, 6.85, w, h, ["2  small intestine", "molecules pass the wall"])
    d = box(c, u, 5.1, w, h, ["3  liver", "a part is changed"])
    e = box(c, u, 3.35, w, h, ["4  heart", "pumps to all places"], BLOOD)
    g = box(c, 11.55, 3.35, 3.3, h, ["head, knee, toe,", "and everything else"], ACTIVE, strong=True)
    k = box(c, 11.55, 1.2, 3.3, h, ["5  kidney", "out with the urine"])
    for p, q in ((a, b), (b, d), (d, e)):
        link(c, p, q)
    link(c, g, k)
    c.arrow((9.2, 3.55), (9.86, 3.55), color=BLOOD, width=1.1)
    c.arrow((9.86, 3.1), (9.2, 3.1), color=BLOOD, width=1.1)
    c.path([(11.55, 3.92), (11.55, 5.1), (9.25, 5.1)], color="muted", width=0.9, arrow="->")
    words(c, 11.4, 4.75, "again and again", pos="left", color="mutedtext")
    words(c, u + 0.2, 5.98, "through the wall into the blood", pos="right", color="mutedtext")
    assert tint(SKIN, 0.5) and s
