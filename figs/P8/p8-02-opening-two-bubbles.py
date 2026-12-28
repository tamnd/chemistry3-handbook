from _p8 import EDGE, GLASS, GREY, METAL, STRUT, page, tint
from _p8_curve import bubble

from chb.figlib import FULL, MARK, figure

COLOURS = "real"


def tube(c, y, open_):
    """A glass tube with both ends turned down and a tap in the middle."""
    for k in (-1, 1):
        a = 0.2 + 0.0 * k
        c.path([(6.7, y + a), (2.2, y + a), (2.2, y - 0.9)], color=GLASS, width=1.8)
        c.path([(6.7, y - a), (2.6, y - a), (2.6, y - 0.9)], color=GLASS, width=1.8)
        c.path([(6.7, y + a), (11.2, y + a), (11.2, y - 0.9)], color=GLASS, width=1.8)
        c.path([(6.7, y - a), (10.8, y - a), (10.8, y - 0.9)], color=GLASS, width=1.8)
    c.circle((6.7, y), 0.42, color=METAL, width=1.2, fill=tint(METAL, 0.55), layer=MARK)
    if open_:
        c.polygon([(6.26, y - 0.13), (7.14, y - 0.13), (7.14, y + 0.13), (6.26, y + 0.13)], fill="white", color=METAL, width=0.6, layer=MARK + 1)
        c.segment((6.7, y + 0.42), (6.7, y + 0.8), color=METAL, width=2.0)
        c.segment((6.4, y + 0.8), (7.0, y + 0.8), color=METAL, width=3.0)
    else:
        c.polygon([(6.57, y - 0.4), (6.83, y - 0.4), (6.83, y + 0.4), (6.57, y + 0.4)], fill="white", color=METAL, width=0.6, layer=MARK + 1)
        c.segment((6.7, y + 0.42), (6.7, y + 0.8), color=METAL, width=2.0)
        c.segment((6.7, y + 0.8), (6.7, y + 0.8), color=METAL, width=3.0)


@figure("p8-02-opening-two-bubbles", size=(FULL, 3.6), kind="drawing",
        alt="Above, a glass tube with a closed tap. A small soap bubble hangs at the left end and a large one at the right end. Below, "
            "the same tube with an open tap. At each end is an empty place with a dashed circle and a question mark.")
def opening(c):
    page(c, FULL, 3.6)
    for y, open_ in ((8.05, False), (3.75, True)):
        tube(c, y, open_)
        c.text((6.7, y + 0.95), STRUT + ("the tap is open" if open_ else "the tap is closed"), pos="above", gap=1)
    bubble(c, 2.4, 7.15 - 0.66, 0.7)
    bubble(c, 11.0, 7.15 - 1.17, 1.2)
    for x, r in ((2.4, 0.95), (11.0, 0.95)):
        c.circle((x, 2.85 - r + 0.03), r, color=GREY, width=1.0, dash="dashed")
        c.text((x, 2.85 - r), "?", size="large", color=EDGE)
    c.text((6.7, 1.6), STRUT + "Which one grows?")
