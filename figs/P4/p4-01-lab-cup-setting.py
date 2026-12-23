"""P4, Chapter 1, fig:rat-lab-cup-setting. The open cup and the dry tablet on the scale, and the phone that looks from the side."""

from _p4_01 import FORWARD, FULL, GREY, UNDER, USED, WATER, page, tint

from chb.figlib import figure


@figure("p4-01-lab-cup-setting", size=(FULL, 2.6), kind="apparatus",
        alt="A table from the side. On a pocket scale lies a light plate. On the plate stands an open cup, less than half full of water, and "
            "beside the cup lies a dry tablet. On the left a phone leans against a book and looks from the side at the number of the "
            "scale. A box shows what the phone sees: 148.90 g. On the right lie safety glasses. Nothing with a lid stands near.")
def setting(c):
    page(c, FULL, 2.6)
    c.segment((0, 0.75), (13.46, 0.75), width=1.2)
    # the scale, its face with the number on the left side
    c.path([(5.6, 0.75), (9.6, 0.75), (9.6, 1.45), (6.2, 1.45)], closed=True, width=0.9, fill=tint("ink", 0.86))
    c.path([(5.72, 0.88), (6.1, 1.33)], color=FORWARD, width=3.0)
    c.path([(6.15, 1.68), (6.4, 1.52), (9.4, 1.52), (9.65, 1.68)], width=1.3, color=GREY)
    # the cup: 100 mL in a tall cup of 250 mL
    b, h, w = 1.58, 2.75, 0.85
    top = b + 0.4 * h
    c.path([(8.4 - w, top), (8.4 - w, b), (8.4 + w, b), (8.4 + w, top)], closed=True, color=None, fill=tint(WATER, 0.8), layer=UNDER)
    c.segment((8.4 - w, top), (8.4 + w, top), color=WATER, width=0.7)
    c.path([(8.4 - w, b + h), (8.4 - w, b), (8.4 + w, b), (8.4 + w, b + h)], width=1.1)
    # the dry tablet on the plate
    c.path([(6.62, 1.58), (7.22, 1.58), (7.22, 1.76), (6.62, 1.76)], closed=True, width=0.8, color=USED, fill=tint(USED, 0.55))
    # the phone and the book
    c.path([(0.75, 0.75), (1.15, 0.75), (1.15, 2.45), (0.75, 2.45)], closed=True, width=0.8, fill=tint("ink", 0.75))
    c.path([(1.42, 0.78), (1.56, 0.83), (1.3, 2.55), (1.16, 2.5)], closed=True, width=0.8, fill=tint("ink", 0.35))
    for y in (0.95, 1.3):
        c.segment((1.42, 2.15), (5.9, y), color=FORWARD, width=0.6, dash="dashed")
    # what the phone sees
    c.rounded_rect(2.0, 3.6, 4.9, 5.0, 0.15, color=FORWARD, width=0.9, fill="white")
    c.text((3.45, 4.3), "148.90 g", pos="center", tick=True)
    c.text((3.45, 5.35), "what the phone sees", pos="center", color=FORWARD)
    c.segment((3.3, 3.6), (3.3, 1.75), color=FORWARD, width=0.5)
    # the glasses
    for x in (11.35, 12.35):
        c.rounded_rect(x - 0.38, 0.82, x + 0.38, 1.35, 0.14, width=1.0, fill=tint(WATER, 0.9))
    c.segment((11.73, 1.15), (11.97, 1.15), width=1.0)
    c.path([(12.73, 1.15), (13.1, 1.1), (13.2, 0.85)], width=1.0)
    # the words
    c.segment((8.4 + w, 3.7), (10.0, 4.2), color="muted", width=0.5)
    c.text((10.05, 4.2), "open cup with", pos="right", gap=1)
    c.text((10.05, 3.75), "100 mL of water", pos="right", gap=1, tick=True)
    c.segment((6.9, 1.8), (6.5, 2.85), color="muted", width=0.5)
    c.text((6.45, 3.05), "dry tablet", pos="center", color=USED)
    c.segment((9.6, 1.6), (10.35, 2.35), color="muted", width=0.5)
    c.text((10.4, 2.45), "light plate", pos="right", gap=0)
    for x, words in ((1.15, "phone"), (7.6, "scale"), (11.6, "glasses for everybody")):
        c.text((x, 0.35), words, pos="center")
