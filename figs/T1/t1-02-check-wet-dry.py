"""T1, Chapter 2, Section 4, the check question. Grass and hay with the share of their water."""

from _t1 import WATER, page, tint, words
from _t1_02 import GRASS, bar

from chb.figlib import FULL, figure

H = 2.1


def heap(c, x, y, w, h, colour):
    pts = [(x, y), (x + 0.1 * w, y + 0.55 * h), (x + 0.3 * w, y + 0.9 * h), (x + 0.5 * w, y + h), (x + 0.72 * w, y + 0.88 * h), (x + 0.9 * w, y + 0.5 * h), (x + w, y)]
    c.path(pts, closed=True, color=colour, width=1.2, fill=tint(colour, 0.6))
    for k in range(9):
        a = x + (0.14 + 0.085 * k) * w
        c.segment((a, y + 0.12 * h), (a + 0.12, y + 0.42 * h), color=colour, width=0.8)


@figure("t1-02-check-wet-dry", size=(FULL, H), kind="drawing",
        alt="Left: a large heap of fresh grass, 500 kilograms, with a bar: 80 percent water, 20 percent dry grass. An arrow with the words some days in the sun. Right: a small heap of hay, its mass is a question mark, with a bar: 20 percent water, 80 percent dry grass.")
def way(c):
    page(c, FULL, H)
    for x, w, h, colour, name, mass, wet in ((0.4, 4.6, 2.0, GRASS, "grass", "500 kg", 0.8), (8.5, 4.6, 0.95, "#A3812B", "hay", "? kg", 0.2)):
        hw = w * (1 if wet > 0.5 else 0.6)
        heap(c, x + (w - hw) / 2, 2.35, hw, h, colour)
        words(c, x + w / 2, 4.85 if wet > 0.5 else 3.8, f"{name}: {mass}")
        parts = [(wet, WATER, "water 80" if wet > 0.5 else "20"), (1 - wet, colour, "20" if wet > 0.5 else "dry 80")]
        bar(c, x, 1.05, w, 0.8, parts)
        words(c, x + w / 2, 0.6, "percent of the whole", colour="mutedtext")
    c.arrow((5.5, 2.9), (8.0, 2.9), width=1.3)
    words(c, 6.75, 3.5, ["some days", "in the sun"])
