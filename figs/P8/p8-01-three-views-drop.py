from _p8 import EDGE, GREY, STRUT, WATER, ball, page, row, shaded

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-01-three-views-drop", size=(FULL, 2.3), kind="three-views",
        alt="Three pictures side by side. Left, a round drop that falls. Middle, a piece of its edge with round molecules, and the "
            "molecules of the outer row are darker. Right, the symbols: Delta G equals gamma times Delta A, and below, smallest A.")
def three_views(c):
    page(c, FULL, 2.3)
    for x, words in ((2.0, "what you see"), (6.7, "what you think of"), (11.3, "what you write")):
        c.text((x, 0.35), STRUT + words)
    shaded(c, 2.0, 3.1, 1.25, WATER, EDGE)
    c.arrow((2.0, 1.7), (2.0, 0.95), color=GREY, width=1.0)
    c.rounded_rect(1.75, 4.05, 2.25, 4.55, 0.02, color="ink", width=0.7)
    c.segment((2.25, 4.55), (4.75, 5.2), color="muted", width=0.4)
    c.segment((2.25, 4.05), (4.75, 1.3), color="muted", width=0.4)
    c.rounded_rect(4.75, 1.2, 8.65, 5.3, 0.05, color="ink", width=0.7)
    for (_, j), (x, y) in row(6, 5, 0.62, 4.98 + 0.13, 1.55, 0.04, 3).items():
        if x < 8.4:
            ball(c, x, y, 0.27, WATER, 0.25 if j == 4 else 0.78, edge=EDGE)
    c.text((6.7, 4.75), STRUT + "outside", color=GREY)
    c.label((11.3, 3.9), r"\Delta G = \gamma\,\Delta A")
    c.label((11.3, 2.9), r"\gamma > 0")
    c.text((11.3, 1.9), STRUT + "so $A$ gets small")
