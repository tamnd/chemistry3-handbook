"""A1, Chapter 9, fig:grv-supervised-view. What one sees in the glass, from the first drop to a clear liquid over the solid."""

from _a1_09 import SOLID, STRUT, W, WATER, floor_layer, glass, lines, page, round_way

from chb.figlib import FULL, figure

H = 2.55


def cloud(c, x, y, r):
    way = [(x - r, y), (x - 0.6 * r, y + 0.7 * r), (x, y + 0.85 * r), (x + 0.7 * r, y + 0.6 * r), (x + r, y - 0.05 * r), (x + 0.5 * r, y - 0.8 * r), (x - 0.4 * r, y - 0.75 * r)]
    c.polygon(round_way(way), fill="#F8FAFC", color="#94A3B8", width=0.7)


@figure("a1-09-lab-supervised-view", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five glasses in a row. In the first one a small white cloud hangs under a falling drop. The second one is white from top to bottom. In the third one the upper part is clear and the lower part is cloudy. In the fourth one a white layer "
            "lies under a clear liquid. In the fifth one a drop falls into the clear liquid and nothing changes.")
def row(c):
    page(c, FULL, H)
    s = W / 5
    words = (("the first", "drops"), ("more", "drops"), ("rest", "begins"), ("a day", "later"), ("one more", "drop"))
    for i, t in enumerate(words):
        x, y = (i + 0.5) * s, 1.6
        if i:
            c.arrow((i * s - 0.14, y + 1.5), (i * s + 0.18, y + 1.5), color="muted", width=1.5)
        glass(c, x, y, 1.75, 3.0, 0.8, "#EEF2F7" if i == 1 else WATER)
        if i == 1:
            c.text((x, y + 1.2), STRUT + "all white", color="mutedtext")
        if i == 2:
            c.polygon([(x - 0.875, y), (x + 0.875, y), (x + 0.875, y + 1.35), (x - 0.875, y + 1.35)], fill="#EEF2F7", color="#94A3B8", width=0.6)
        if i > 1:
            floor_layer(c, x, y + 0.02, 1.7, (0.2, 0.5, 0.5)[i - 2], i, SOLID)
        if i in (0, 4):
            c.polygon([(x, 5.75), (x + 0.13, 5.43), (x + 0.1, 5.28), (x, 5.22), (x - 0.1, 5.28), (x - 0.13, 5.43)], fill=WATER, color="#1D4ED8", width=0.9)
        if i == 0:
            cloud(c, x, y + 1.85, 0.42)
        lines(c, x, 0.8, t, color="mutedtext")
