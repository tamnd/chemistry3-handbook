"""S13, Chapter 2, fig:foi-lab-setup. The home lab as the player sees it: a board on books, a box under it, and a ball."""

from _s13 import page

from chb.figlib import BACK, WIDE, figure

WOOD, BOOK, CLAY = "#C69C6D", ("#4C7391", "#8C3B2E", "#3F7D3A"), "#B45309"


@figure("s13-02-lab-hidden-setup", size=(WIDE, 1.65), kind="apparatus",
        alt="The board from the front. It lies on two piles of books over a sheet of paper on the floor. A flat box hides under it. A "
            "ball of clay, 2 cm wide, lies in front of the gap.")
def setup(c):
    page(c, WIDE, 1.65)
    c.segment((0.2, 0.75), (10.6, 0.75), color="#6B7280", width=1.2)
    c.polygon([(0.9, 0.75), (10.0, 0.75), (10.0, 0.83), (0.9, 0.83)], fill="#F8FAFC", color="#9CA3AF", width=0.5)
    for x in (3.0, 8.3):
        for k in range(3):
            c.polygon([(x, 0.83 + 0.55 * k), (x + 1.0, 0.83 + 0.55 * k), (x + 1.0, 1.36 + 0.55 * k), (x, 1.36 + 0.55 * k)], fill=BOOK[k], color="white", width=0.8)
    c.polygon([(2.8, 2.5), (9.5, 2.5), (9.5, 2.75), (2.8, 2.75)], fill=WOOD, color="#7C5A3A", width=0.8)
    c.polygon([(5.3, 0.83), (7.0, 0.83), (7.0, 2.1), (5.3, 2.1)], fill="#E5E7EB", color="#4B5563", width=0.9, layer=BACK)
    c.circle((4.65, 1.02), 0.3, fill=CLAY, color="#7C2D12", width=0.7)
    c.text((6.15, 2.77), "board", pos="above", gap=2)
    c.text((6.15, 1.46), "hidden", pos="center")
    c.text((5.0, 0.72), "clay ball", pos="below", gap=2)
    c.text((1.6, 0.7), "paper", pos="below", gap=2)
    c.text((3.5, 0.7), "books", pos="below", gap=2)
