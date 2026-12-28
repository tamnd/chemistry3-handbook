"""B3, Chapter 5, fig:dmg-opening. Three minutes in one cell: the mean number of purines that fall is computed in ex:dmg-three-minutes."""

from _b3 import EDGE, GREY, page
from _b3_05 import PAIR, comb
from _b3_strand import base, partner
from chb.figlib import FULL, figure


@figure("b3-05-opening-ten-letters", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A person sits with a book. Lines lead from the person to a large round window with two strands of DNA. Ten long letters, A and G, have fallen from the strands and lie below, and ten sugars stand without a letter.")
def opening_ten_letters(c):
    page(c, FULL, 3.0)
    ink = "#334155"
    c.path([(0.5, 0.45), (0.5, 2.0), (2.1, 2.0), (2.1, 0.45)], color=EDGE, width=2.0)
    c.segment((0.5, 2.0), (0.5, 4.3), color=EDGE, width=2.0)
    c.circle((1.25, 5.0), 0.52, fill="#F1D3B3", color=ink, width=1.2)
    c.polygon([(0.75, 2.1), (0.8, 4.2), (1.75, 4.2), (1.7, 2.1)], fill="#7C93B5", color=ink, width=1.2)
    c.path([(1.4, 2.35), (2.75, 2.35), (2.75, 0.5), (3.05, 0.5)], color=ink, width=5.0)
    c.path([(1.45, 3.9), (1.8, 3.1), (2.5, 3.35)], color=ink, width=3.0)
    c.polygon([(2.35, 3.2), (2.75, 3.35), (2.85, 4.15), (2.45, 4.0)], fill="white", color=ink, width=1.2)
    c.polygon([(2.75, 3.35), (3.2, 3.25), (3.3, 4.05), (2.85, 4.15)], fill="white", color=ink, width=1.2)
    for y in (7.3, 0.35):
        c.segment((1.7, 3.55), (4.35, y), color="#CBD5E1", width=0.9)
    c.rounded_rect(4.35, 0.35, 13.35, 7.3, 0.5, fill="#F8FAFC", color=GREY, width=1.2)
    rows = (("CTGACATCGACTT", (3, 9), (1, 6, 12)), ("TACCGTATCATGC", (4, 6), (2, 8, 12)))     # the letters above, and the places that are empty above and below
    fallen = ""
    for j, (top, up, down) in enumerate(rows):
        y, low = (5.0, 2.45)[j], partner(top)
        fallen += "".join(top[k] for k in up) + "".join(low[k] for k in down)
        comb(c, 5.15, y + PAIR, "".join("_" if k in up else a for k, a in enumerate(top)), up=False, ends=False)
        comb(c, 5.15, y, "".join("_" if k in down else a for k, a in enumerate(low)), up=True, five="right", ends=False)
    if len(fallen) != 10 or set(fallen) - set("AG"):
        raise ValueError(f"the fallen letters are {fallen}")
    for k, a in enumerate(fallen):
        x, y = 5.2 + 0.8 * k, 1.05 + (0.18, -0.1, 0.05, 0.22, -0.05)[k % 5]
        base(c, x, y - 0.2, a, True, 0.46)
