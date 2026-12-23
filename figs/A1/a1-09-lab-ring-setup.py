"""A1, Chapter 9, fig:grv-ring-setup. Two light dishes under one roof of paper: one gets the water, the other one stays empty."""

from _a1_09 import ANALYTE, STRUT, WALL, WATER, page

from chb.figlib import FULL, figure

H = 2.35


def dish(c, x, y, w=3.4, h=0.85, level=0.0):
    a, b = 0.42 * w, 0.5 * w
    if level:
        s = a + (b - a) * level
        c.polygon([(x - a, y), (x + a, y), (x + s, y + level * h), (x - s, y + level * h)], fill=WATER, color=None)
        c.segment((x - s, y + level * h), (x + s, y + level * h), color=ANALYTE, width=0.8)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], color=WALL, width=1.6)


@figure("a1-09-lab-ring-setup", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with two flat dishes side by side under one folded roof of paper that is open at the sides. Dish R holds a layer of water. Dish E is empty. Each dish has a label with the words Lab. Do not drink. Arrows show air that goes in under the roof and water vapour that goes out.")
def setup(c):
    page(c, FULL, H)
    c.segment((0.8, 1.35), (12.66, 1.35), color="#A8A29E", width=3.0)
    c.path([(1.5, 1.4), (1.5, 3.3), (6.73, 4.9), (11.96, 3.3), (11.96, 1.4)], color="#A8A29E", width=0.9, dash="dashed")
    c.path([(1.2, 3.2), (6.73, 4.95), (12.26, 3.2)], color="#78716C", width=2.4)
    dish(c, 4.2, 1.45, level=0.7)
    dish(c, 9.26, 1.45)
    for x in (4.2, 9.26):
        c.polygon([(x - 1.3, 1.52), (x + 1.3, 1.52), (x + 1.3, 1.92), (x - 1.3, 1.92)], fill="#FFFFFF", color="#1F2937", width=0.7)
        c.text((x, 1.72), STRUT + "Lab. Do not drink", size="scriptsize")
    c.text((6.73, 5.45), STRUT + "a roof of paper, open at the sides", color="mutedtext")
    c.text((4.2, 0.85), STRUT + "\\textbf{R}, the ring: gets the water")
    c.text((9.26, 0.85), STRUT + "\\textbf{E}, empty: feels the same air")
    for x in (3.4, 4.2, 5.0):
        c.path([(x, 2.4), (x + 0.12, 2.65), (x - 0.12, 2.9), (x, 3.2)], color=ANALYTE, width=1.1, arrow="->")
    c.arrow((0.25, 2.3), (1.25, 2.3), color="muted", width=1.4)
    c.arrow((12.2, 2.3), (13.2, 2.3), color="muted", width=1.4)
    c.text((0.75, 2.65), STRUT + "air", color="mutedtext")
    c.text((12.7, 2.65), STRUT + "air", color="mutedtext")
