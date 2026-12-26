"""T1, Chapter 3, the opening. One loaf on one scale, in the evening and in the morning."""

from _t1 import BACK, GREY, page, tint, words
from _t1_03 import bread, scale

from chb.figlib import FULL, figure

H = 2.45


@figure("t1-03-opening-two-weighings", size=(FULL, H), kind="drawing",
        alt="Two pictures side by side. In the evening, with a moon in the window, a cut loaf lies on a kitchen scale that shows 700 g. In the morning, with the sun in the window, the same loaf lies on the same scale, which shows 660 g.")
def way(c):
    page(c, FULL, H)
    for x, name, sky, g in ((0.2, "in the evening", "#334155", "700 g"), (6.95, "in the morning", "#FDE68A", "660 g")):
        c.rounded_rect(x, 0.7, x + 6.3, 6.1, 0.15, width=0.9, color=GREY, fill=tint(GREY, 0.95), layer=BACK)
        c.path([(x + 0.05, 0.75), (x + 6.25, 0.75), (x + 6.25, 1.35), (x + 0.05, 1.35)], closed=True, color=None, fill=tint("#8A6D3B", 0.6), layer=BACK)
        c.segment((x, 1.35), (x + 6.3, 1.35), width=0.9)
        c.path([(x + 4.45, 3.7), (x + 5.9, 3.7), (x + 5.9, 5.6), (x + 4.45, 5.6)], closed=True, width=1.2, fill=tint(sky, 0.15), layer=BACK)
        if g == "700 g":
            c.circle((x + 5.3, 4.95), 0.33, color=None, fill="#FEF9C3")
            c.circle((x + 5.45, 5.05), 0.28, color=None, fill=tint(sky, 0.15))
            for a, b in ((4.75, 5.3), (4.85, 4.2), (5.6, 4.25)):
                c.circle((x + a, b), 0.03, color=None, fill="#FEF9C3")
        else:
            c.circle((x + 5.05, 4.55), 0.36, color="#D97706", width=0.8, fill="#FBBF24")
        c.segment((x + 5.175, 3.7), (x + 5.175, 5.6), width=1.0)
        top = scale(c, x + 0.75, 1.35, g, w=3.3)
        bread(c, x + 1.0, top, 2.8, 1.75)
        words(c, x + 3.15, 0.35, name)
