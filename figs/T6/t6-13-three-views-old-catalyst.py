"""T6, Chapter 13, opening. An old catalyst in three views."""

from _t6 import GREY, LINE, STEEL, cross, mol, page, panel, rect, soft, tint, words
from _t6_13 import COKE, LIVE, left, sulfur

from chb.figlib import BACK, FULL, MARK, figure

H = 2.95


@figure("t6-13-three-views-old-catalyst", size=(FULL, H), kind="three-views",
        alt="Three views of an old catalyst. What you see: a report with three rows, 95 percent on day 1, 88 on day 50 and 78 on day 100. What the molecules do: of eight places on a metal two are covered by black coke, two hold sulfur, one is gone, and at three places violet molecules can still react. What the symbols say: the activity is the rate now over the rate when fresh, over a falling curve.")
def draw(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    rect(c, 0.85, 1.75, 3.65, 6.45, colour=LINE, width=1.0, fill="#ffffff", layer=BACK)
    words(c, 2.25, 6.05, "Report")
    c.segment((1.05, 5.75), (3.45, 5.75), color=GREY, width=0.8)
    for k, (d, x) in enumerate((("day 1", 95), ("day 50", 88), ("day 100", 78))):
        words(c, 1.05, 5.2 - 1.05 * k, d, pos="right", gap=0)
        words(c, 3.45, 5.2 - 1.05 * k, rf"{x} \%", pos="left", gap=0)
    words(c, 2.25, 0.85, ["A lower number", "on a sheet of paper."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    rect(c, 4.75, 1.7, 8.75, 2.9, colour=None, width=0, fill=tint(STEEL, 0.35))
    for k, what in enumerate("fcsf-csf"):
        x, y = 5.0 + 0.5 * k, 3.0
        c.path([(x - 0.2, 3.1), (x - 0.14, 2.86), (x + 0.14, 2.86), (x + 0.2, 3.1)], color=LINE, width=1.4)
        if what == "c":
            c.path(soft([(x - 0.24, 2.9), (x - 0.2, 3.35), (x + 0.02, 3.5), (x + 0.24, 3.3), (x + 0.22, 2.9)], closed=True), closed=True, color=COKE, width=0.8, fill=COKE, layer=MARK)
        elif what == "s":
            sulfur(c, x, y + 0.16, 0.21)
        elif what == "-":
            cross(c, x, y + 0.02, 0.15)
        else:
            mol(c, x, y + 0.1, "A", 0.14)
    for x, y in ((5.1, 5.9), (6.0, 5.3), (6.9, 6.0), (7.7, 5.2), (8.4, 5.9), (5.4, 4.6), (7.1, 4.5), (8.3, 4.4)):
        mol(c, x, y, "A", 0.14)
    mol(c, 6.4, 4.3, "B", 0.14)
    words(c, 6.75, 2.2, "the metal")
    words(c, 6.75, 0.85, ["Places are covered,", "taken or gone."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    words(c, 11.2, 5.75, r"$a = \frac{\text{rate now}}{\text{rate when fresh}}$")
    c.path([(9.95, 4.7), (9.95, 2.35), (12.9, 2.35)], color=LINE, width=1.1)
    c.path([(9.95 + 2.8 * i / 40, 2.35 + 2.0 * left(300 * i / 40)) for i in range(41)], color=LIVE, width=2.0)
    words(c, 9.75, 4.35, "1", pos="left", gap=0)
    words(c, 9.75, 2.4, "0", pos="left", gap=0)
    words(c, 11.4, 2.0, "time", colour="mutedtext")
    words(c, 11.2, 0.85, ["One number for", "all that was lost."])
