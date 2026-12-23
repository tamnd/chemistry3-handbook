"""F3, Chapter 2, fig:usi-who-has-changed. Two stories about the kilogram and its copies that end in one picture."""

from _f3_02 import GOOD, POINT, tint

from chb.figlib import FULL, figure


@figure("f3-02-who-has-changed", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two rows of blocks. In the first story the original kilogram stays as it was and the copy has gained a small "
            "piece on top. In the second story the copy stays as it was and the original has lost a piece, drawn with a "
            "dashed line. From both rows an arrow leads to one balance. It shows the copy lower by 25 micrograms.")
def who_has_changed(c):
    c.view(0, 381.6, 0, 187.2)
    w, h, d = 34, 34, 8

    def block(x, y, height, words, colour):
        c.polygon([(x, y), (x + w, y), (x + w, y + height), (x, y + height)], fill=tint(colour, 0.7), color=colour, width=0.9)
        c.text((x + w / 2, y - 8), words, gap=0)

    for y, story, gained in ((112, "The copy has gained.", True), (20, "The original has lost.", False)):
        c.text((4, y + h + 22), story, pos="right", gap=0)
        x1, x2 = 14, 84
        block(x1, y, h if gained else h - d, "original", GOOD)
        block(x2, y, h, "copy", POINT)
        c.segment((x1 - 8, y + h), (x2 + w + 8, y + h), color="muted", width=0.5, dash="dashed")
        if gained:
            c.polygon([(x2, y + h), (x2 + w, y + h), (x2 + w, y + h + d), (x2, y + h + d)], fill=POINT, color=POINT, width=0.9)
        else:
            c.polygon([(x1, y + h - d), (x1 + w, y + h - d), (x1 + w, y + h), (x1, y + h)], color=GOOD, width=0.7, dash="dashed")
    c.arrow((142, 134), (206, 112), width=1.2)
    c.arrow((142, 42), (206, 66), width=1.2)
    # The balance: one beam, with the copy lower.
    px, py = 294, 128
    c.polygon([(px, py), (px - 12, 36), (px + 12, 36)], fill=tint("muted", 0.7), color="muted", width=0.8)
    c.segment((px - 40, 36), (px + 40, 36), color="muted", width=1.4)
    a, b = (px - 58, py + 9), (px + 58, py - 9)
    c.segment(a, b, width=1.8)
    c.point((px, py), r=2.4)
    for (x, y), words, colour in ((a, "original", GOOD), (b, "copy", POINT)):
        c.segment((x, y), (x - 20, y - 52), width=0.6)
        c.segment((x, y), (x + 20, y - 52), width=0.6)
        c.segment((x - 24, y - 52), (x + 24, y - 52), width=1.4)
        c.polygon([(x - 11, y - 51), (x + 11, y - 51), (x + 11, y - 29), (x - 11, y - 29)], fill=tint(colour, 0.7), color=colour, width=0.9)
        c.text((x, y - 61), words, gap=0)
    c.text((px, 170), "What people see:", gap=0)
    c.text((px, 157), "a difference of about 25 µg", gap=0)
