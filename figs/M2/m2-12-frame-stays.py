"""Layers of titanium and oxygen lose their guests and close, and a void remains. The moving twin is interactive/frame-stays."""

from _m2_making import *

WIDE, HIGH, ROW, SHUT = 2.6, 3.6, 0.9, 0.36            # cm: the crystal, the distance of its layers with guests and without


def sheet(c, x, y, wide=WIDE):
    """One layer of the frame, as a band with a zigzag of bonds."""
    n = round(wide / 0.26)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + 0.27), (x, y + 0.27)], fill=tint(TEAL, 0.72), color=TEAL, width=0.9)
    c.path([(x + wide * k / n, y + (0.03 if k % 2 else 0.24)) for k in range(n + 1)], color=TEAL, width=0.8)


@figure("m2-12-frame-stays", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Four pictures of one crystal with four layers of titanium and oxygen. First: large potassium ions lie between the layers. Second: smaller H3O ions lie there. Third: the guests are gone, the layers have closed, and the stack is lower. Fourth: a whole crystal has its old outline and its old direction, and in its middle there is an empty room with flat faces.")
def frame(c):
    page(c, FULL, 2.4)
    y0 = 1.25
    lefts = [0.35 + 3.38 * k for k in range(4)]
    for k, x in enumerate(lefts):
        words(c, x + WIDE / 2, 5.6, str(k + 1), colour="mutedtext")
        if k < 3:
            c.arrow((x + WIDE + 0.12, 3.0), (x + WIDE + 0.66, 3.0), color="ink", width=1.5)
    for k, name, r in ((0, r"$\mathrm{K^+}$", 0.24), (1, r"$\mathrm{H_3O^+}$", 0.17)):
        gap = ROW if k == 0 else 0.8
        for j in range(4):
            sheet(c, lefts[k], y0 + 0.15 + j * gap)
            if j < 3:
                for i in range(4):
                    c.circle((lefts[k] + 0.35 + 0.63 * i, y0 + 0.15 + 0.135 + (j + 0.5) * gap), r, fill=tint(OTHER if k == 0 else BLUE, 0.7), color=OTHER if k == 0 else BLUE, width=0.9)
        c.text((lefts[k] + WIDE / 2, 0.75), name, color=OTHER if k == 0 else BLUE)
    for j in range(4):
        sheet(c, lefts[2], y0 + 0.15 + j * SHUT)
    words(c, lefts[2] + WIDE / 2, 0.75, "closed")
    x = lefts[3]
    n = 9
    for j in range(n):
        y = y0 + 0.15 + j * SHUT
        if 3 <= j <= 5:
            sheet(c, x, y, 0.78)
            sheet(c, x + WIDE - 0.78, y, 0.78)
        else:
            sheet(c, x, y)
    words(c, x + WIDE / 2, y0 + 0.15 + 4 * SHUT + 0.13, "void")
    words(c, x + WIDE / 2, 0.75, "the old outline")
    note(c, 0.35, 0.22, "flat model; picture 4 shows more of the crystal", "right")
