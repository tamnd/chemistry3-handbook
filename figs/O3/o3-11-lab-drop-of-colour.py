"""O3, Chapter 11, fig:ipr-lab-drop-of-colour. A glass with water and oil, drops of food colour and a pinch of paprika."""

from _o3_11 import GREY, POOR, RICH, STRUT, UNDER, page, tint, words
from chb.figlib import FULL, figure


@figure("o3-11-lab-drop-of-colour", size=(FULL, 2.55), kind="apparatus",
        alt="A straight glass with water below and oil above. Three red drops fall through the oil as small balls. In the water one drop has opened into a red cloud. A spoon with a little orange powder is held low over the oil. Paper lies under the glass, and safety glasses lie beside it.")
def views(c):
    page(c, FULL, 2.55)
    c.segment((1.2, 0.75), (12.3, 0.75), color="ink", width=1.0)
    c.rounded_rect(3.6, 0.75, 9.9, 0.86, 0.03, color=GREY, width=0.7, fill="white")
    x0, x1 = 5.1, 8.3
    c.path([(x0, 0.9), (x1, 0.9), (x1, 3.1), (x0, 3.1)], closed=True, color=None, fill=tint(POOR, 0.88), layer=UNDER)
    c.path([(x0, 3.1), (x1, 3.1), (x1, 4.4), (x0, 4.4)], closed=True, color=None, fill=tint("#D97706", 0.8), layer=UNDER)
    for y in (3.1, 4.4):
        c.segment((x0, y), (x1, y), color=GREY, width=0.7)
    c.path([(x0, 5.2), (x0, 0.9), (x1, 0.9), (x1, 5.2)], color="ink", width=1.3)
    for x, y in ((5.8, 4.0), (5.9, 3.55), (5.75, 3.24)):
        c.circle((x, y), 0.12, fill=RICH, color=RICH)
    for r, k in ((0.62, 0.8), (0.42, 0.62), (0.22, 0.4)):
        c.circle((5.95, 2.2), r, fill=tint(RICH, k), color=None)
    c.path([(7.1, 4.72), (7.25, 4.58), (7.75, 4.58), (7.9, 4.72)], closed=True, color=GREY, width=1.0, fill=tint(GREY, 0.75))
    c.segment((7.9, 4.72), (10.4, 5.75), color=GREY, width=2.4)
    c.circle((7.5, 4.74), 0.11, fill="#C2410C", color=None)
    for q in ((7.3, 4.42), (7.55, 4.36), (7.75, 4.44), (7.45, 4.25)):
        c.circle(q, 0.045, fill="#C2410C", color=None)
    for x, y, a, b, t in ((3.2, 3.75, 5.6, 3.75, "oil"), (3.2, 1.6, 5.4, 1.6, "water"), (3.2, 4.6, 5.65, 4.02, "food colour")):
        c.text((x, y), STRUT + t, pos="left", gap=0)
        c.segment((x + 0.12, y), (a, b), color=GREY, width=0.7)
    words(c, 10.5, 5.75, "a pinch of paprika")
    words(c, 10.05, 1.1, "paper", "mutedtext")
    for x in (10.35, 11.15):
        c.rounded_rect(x, 2.4, x + 0.65, 2.85, 0.15, color=POOR, width=1.1, fill=tint(POOR, 0.92))
    c.segment((11.0, 2.65), (11.15, 2.65), color=POOR, width=1.1)
    c.text((11.1, 2.05), STRUT + "worn on the eyes", size="footnotesize")
