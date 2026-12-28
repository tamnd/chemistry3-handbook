"""T6, Chapter 10, section 7. The four cups of the home lab."""

# names
from _t6 import A, B, GREY, LINE, STEEL, TANK, page, rect, says, tint, words

from chb.figlib import BACK, FULL, figure
# end

H = 3.3


@figure("t6-10-lab-four-cups", size=(FULL, H), kind="apparatus",
        alt="Four open cups on a tray, seen from the side. Upper row, still: cup A with a lump and cup C with grains. Lower row, stirred: cup B with a lump and a spoon and cup D with grains and a spoon. A note beside the tray says LAB, do not drink.")
def way(c):
    page(c, FULL, H)
    for name, x, y, lump, spoon in (("A", 5.0, 4.65, True, False), ("C", 9.0, 4.65, False, False), ("B", 5.0, 1.45, True, True), ("D", 9.0, 1.45, False, True)):
        c.path([(x - 0.72, y), (x + 0.72, y), (x + 0.89, y + 1.45), (x - 0.89, y + 1.45)], closed=True, color=None, width=0, fill=tint(TANK, 0.86), layer=BACK)
        c.path([(x - 0.98, y + 2.1), (x - 0.72, y), (x + 0.72, y), (x + 0.98, y + 2.1)], color=STEEL, width=2.0)
        c.segment((x - 0.89, y + 1.45), (x + 0.89, y + 1.45), color=TANK, width=1.0)
        if lump:
            rect(c, x - 0.24, y + 0.03, x + 0.24, y + 0.47, colour=B, width=1.2, fill=tint(B, 0.85))
        else:
            for i in range(9):
                for j in range(1 + (4 - abs(4 - i)) // 2):
                    c.circle((x - 0.44 + 0.11 * i, y + 0.07 + 0.1 * j), 0.045, fill=tint(B, 0.7), color=B, width=0.6)
        if spoon:
            c.segment((x + 0.62, y + 2.5), (x + 0.25, y + 0.85), color=STEEL, width=3.0)
            c.circle((x + 0.22, y + 0.72), 0.16, fill=tint(STEEL, 0.4), color=STEEL, width=1.2)
        words(c, x - 1.35, y + 1.0, name)
    words(c, 5.0, 7.55, "one lump")
    words(c, 9.0, 7.55, "the grains of one lump")
    words(c, 1.5, 5.6, ["still"])
    words(c, 1.5, 2.4, ["stirred"])
    c.segment((3.0, 4.6), (10.6, 4.6), color=GREY, width=1.0)
    c.path([(2.7, 1.55), (2.85, 1.38), (10.75, 1.38), (10.9, 1.55)], color=LINE, width=2.0)
    words(c, 6.8, 0.95, "tray", colour="mutedtext")
    c.rounded_rect(11.0, 3.6, 13.3, 5.0, 0.1, fill="white", color=LINE, width=1.0)
    words(c, 12.15, 4.3, ["LAB,", "do not drink"])
    says(c, 13.35, 0.4, "drawn")
