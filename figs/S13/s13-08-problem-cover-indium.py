"""S13, Chapter 8, fig:men-problem-cover-indium. The four neighbours of indium with mass and density."""

from _s13 import page
from _s13_08 import slip
from _s13_cards import card

from chb.figlib import figure

AROUND = (("Ga", 0, 1), ("Cd", -1, 0), ("Sn", 1, 0), ("Tl", 0, -1))


@figure("s13-08-problem-cover-indium", size=(3.7, 2.6), kind="drawing",
        alt="An empty place with a question mark. " + " ".join(f"{w}: {card(s).name}, mass {card(s).mass:.2f}, density {card(s).density:.2f}."
                                                                for w, s in (("Above", "Ga"), ("Left", "Cd"), ("Right", "Sn"), ("Below", "Tl"))))
def cover(c):
    page(c, 3.7, 2.6)
    w, h, mx, my = 2.5, 1.9, 4.7, 3.3
    for s, i, j in AROUND:
        g = card(s)
        slip(c, mx + 2.75 * i - w / 2, my + 2.12 * j - h / 2, s, top=f"{g.mass:.2f}", low=f"{g.density:.2f}", w=w, h=h, family=3 if i == 0 else 2 if i < 0 else 4)
    c.rounded_rect(mx - w / 2, my - h / 2, mx + w / 2, my + h / 2, 0.05, color="#BE123C", width=1.6, dash="dashed")
    c.label((mx, my), "?", pos="center", size="large", color="#BE123C")
