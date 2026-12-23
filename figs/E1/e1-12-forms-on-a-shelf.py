"""E1, Chapter 12, fig:pil-forms. Six dosage forms and their ways into the body."""

from _e1 import page
from _e1_12 import ACTIVE, COAT, HELPER, SKIN, block, ellipse, hashed, lens, rod, tint, words

from chb.figlib import FULL, figure

FORMS = [("tablet, capsule", "through the gut"), ("syrup", "through the gut"), ("cream", "stays near the skin"),
         ("patch", "slowly through skin"), ("spray", "nose or lung"), ("needle", "at once")]


@figure("e1-12-forms-on-a-shelf", size=(FULL, 2.1), kind="drawing",
        alt="A shelf with six dosage forms, each with its way: tablet and capsule through the gut, syrup through the gut, cream stays near the skin, patch slowly through the skin, "
            "spray to the nose or the lung, needle at once into the body.")
def forms(c):
    page(c, FULL, 2.1)
    step = 13.46 / 6
    block(c, 0.05, 1.42, 13.41, 1.6, color="ink", width=0.8, fill="#C8A46E")
    for k, (name, way) in enumerate(FORMS):
        x = step * (k + 0.5)
        words(c, x, 1.02, name)
        for i, t in enumerate(way.split(" ", 1) if len(way) > 14 else [way]):
            words(c, x, 0.58 - 0.4 * i, t, color="mutedtext")
    x = step * 0.5
    c.path(lens((x - 0.4, 1.86), 1.0, 0.5), closed=True, color="ink", width=0.9, fill="white")
    c.path(rod((x + 0.05, 2.45), 25, 0.75, 0.24), closed=True, color=COAT, width=0.9, fill=tint(COAT, 0.7))
    c.path([*rod((x + 0.05, 2.45), 25, 0.34, 0.24)[21:], (x + 0.46, 2.38), (x + 0.26, 2.81)], closed=True, color=COAT, width=0.9, fill="white")
    x = step * 1.5
    c.rounded_rect(x - 0.6, 1.6, x + 0.6, 4.0, 0.16, color="#7A3E12", width=1.0, fill=tint("#B45309", 0.45))
    block(c, x - 0.25, 4.0, x + 0.25, 4.3, color="#7A3E12", width=0.9, fill=tint("#B45309", 0.45))
    c.rounded_rect(x - 0.34, 4.3, x + 0.34, 4.7, 0.05, color="ink", width=0.9, fill="white")
    block(c, x - 0.6, 2.2, x + 0.6, 3.3, color="#7A3E12", width=0.7, fill="white")
    x = step * 2.5
    c.path([(x - 0.45, 1.98), (x + 0.45, 1.98), (x + 0.62, 4.5), (x - 0.62, 4.5)], closed=True, color="ink", width=0.9, fill=tint("#0F6868", 0.75))
    block(c, x - 0.26, 1.6, x + 0.26, 1.98, color="ink", width=0.9, fill="white")
    c.segment((x - 0.62, 4.36), (x + 0.62, 4.36), color="ink", width=0.7)
    x = step * 3.5
    c.rounded_rect(x - 0.85, 1.6, x + 0.85, 2.2, 0.06, color="muted", width=0.8, fill=SKIN)
    c.path([(x - 0.6, 2.2), (x + 0.6, 2.2), (x + 0.52, 2.42), (x - 0.52, 2.42)], closed=True, color="ink", width=0.9, fill=tint(HELPER, 0.1))
    for d in (-0.4, 0, 0.4):
        c.arrow((x + d, 2.24), (x + d, 1.78), color=ACTIVE, width=1.0)
    c.rounded_rect(x - 0.6, 3.0, x + 0.6, 4.2, 0.18, color="ink", width=0.9, fill=tint(HELPER, 0.3))
    c.rounded_rect(x - 0.33, 3.27, x + 0.33, 3.93, 0.08, color="muted", width=0.7, fill="white")
    x = step * 4.5
    c.rounded_rect(x - 0.45, 1.6, x + 0.45, 3.4, 0.12, color="ink", width=0.9, fill=tint("#1D4ED8", 0.8))
    c.path([(x - 0.3, 3.4), (x + 0.3, 3.4), (x + 0.12, 3.75), (x + 0.12, 4.35), (x - 0.12, 4.35), (x - 0.12, 3.75)], closed=True, color="ink", width=0.9, fill="white")
    for n in range(26):
        d = 0.15 + 0.65 * hashed(n, 1)
        c.circle((x + (hashed(n, 2) - 0.5) * 1.1 * d, 4.35 + d), 0.022, color=None, fill="#1D4ED8", n=8)
    x = step * 5.5
    block(c, x - 0.24, 2.5, x + 0.24, 4.1, color="ink", width=0.9, fill="white")
    block(c, x - 0.24, 2.5, x + 0.24, 3.4, color="ink", width=0.5, fill=tint(ACTIVE, 0.7))
    block(c, x - 0.06, 3.4, x + 0.06, 4.6, color="ink", width=0.7, fill="#C9CED6")
    block(c, x - 0.32, 4.6, x + 0.32, 4.72, color="ink", width=0.8, fill="#C9CED6")
    block(c, x - 0.36, 4.1, x + 0.36, 4.2, color="ink", width=0.8, fill="#C9CED6")
    c.segment((x, 2.5), (x, 1.65), color="ink", width=1.0)
    assert ellipse((0, 0), 1, 1)
