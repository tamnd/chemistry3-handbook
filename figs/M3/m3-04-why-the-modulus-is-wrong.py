"""M3, Chapter 4, section 2. Three places where a stretch of a few hundredths of a millimetre is lost or found."""

# names
import math

from _m3 import CRACK, GREY, LINE, METAL, arrow, line, page, rect, says, soft, words
from _m3_04 import kind, pulls

from chb.figlib import FULL, figure, tint
# end

H = 2.9


@figure("m3-04-why-the-modulus-is-wrong", size=(FULL, H), kind="drawing",
        alt="Three drawings of a bar between two grips. First: the way of the grips. The grips slide a little on the bar and the frame of the machine bends, so the grips move 1.13 millimetres at 200 megapascals while the bar gets 0.05 millimetres longer between the marks. Second: a gauge with two blades sits on the bar, and one blade has slid by a hundredth of a millimetre. Third: the bar was a little bent before the test, and the pull straightens it, so one side gets longer than the other.")
def why(c):
    page(c, FULL, H)
    s = 2.54 * FULL / 3
    heads = ("the grips and the frame", "a blade that slides", "a bar that is not straight")
    for k in range(3):
        x = s * (k + 0.5)
        words(c, x, 6.95, rf"\textbf{{{heads[k]}}}")
        if k:
            c.segment((s * k, 0.9), (s * k, 7.1), color="light", width=0.8)
    # one: grips and frame
    x = s * 0.5
    rect(c, x - 0.22, 1.9, x + 0.22, 5.7, colour=METAL, width=1.0, fill=tint(METAL, 0.55))
    for y in (1.95, 4.95):
        for side in (-1, 1):
            rect(c, x + side * 0.22, y, x + side * 0.75, y + 0.7, colour=LINE, width=1.0, fill=tint(LINE, 0.75))
    for side in (-1, 1):
        rect(c, x + side * 1.5 - 0.1, 1.5, x + side * 1.5 + 0.1, 6.1, colour=GREY, width=0.9, fill=tint(GREY, 0.75))
    c.path(soft([(x - 1.6, 6.1), (x - 0.6, 5.98), (x + 0.6, 5.98), (x + 1.6, 6.1)]), color=GREY, width=4)
    c.path(soft([(x - 1.6, 1.5), (x - 0.6, 1.62), (x + 0.6, 1.62), (x + 1.6, 1.5)]), color=GREY, width=4)
    c.path([(x + 0.95, 5.0), (x + 0.95, 5.6)], arrow="->", color=CRACK, width=1.8)
    words(c, x, 1.12, "the grips move 1.13 mm", colour=CRACK)
    words(c, x, 0.7, "the bar needs 0.05 mm", colour="mutedtext")
    # two: the blade
    x = s * 1.5
    rect(c, x - 0.35, 1.5, x + 0.35, 6.1, colour=METAL, width=1.0, fill=tint(METAL, 0.55))
    for y, slid in ((2.4, 0), (5.2, 0.22)):
        c.polygon([(x + 0.35, y + slid), (x + 0.75, y + slid + 0.16), (x + 0.75, y + slid - 0.16)], fill=tint(LINE, 0.4), color=LINE, width=1.0)
        c.segment((x + 0.75, y + slid), (x + 1.35, y), color=LINE, width=2.2)
    rect(c, x + 1.35, 2.2, x + 1.65, 5.4, colour=LINE, width=1.0, fill=tint(LINE, 0.8))
    c.segment((x - 0.35, 5.2), (x + 0.35, 5.2), color="mutedtext", width=0.8, dash="dashed")
    c.path([(x - 0.6, 5.2), (x - 0.6, 5.42)], arrow="->", color=CRACK, width=1.6)
    words(c, x - 0.7, 5.3, "0.01 mm", pos="left", colour=CRACK, gap=0)
    words(c, x, 1.12, "the gauge reads its own way", colour=CRACK)
    words(c, x, 0.7, "and not the way of the bar", colour="mutedtext")
    # three: the bent bar
    x = s * 2.5
    mid = [(x - 0.5 * math.sin(math.pi * i / 20), 1.5 + 4.6 * i / 20) for i in range(21)]
    c.path([(a - 0.3, b) for a, b in mid] + [(a + 0.3, b) for a, b in reversed(mid)], closed=True, color=METAL, width=1.0, fill=tint(METAL, 0.55))
    pulls(c, x, 1.5, 6.1, size=0.42)
    c.path([(x + 0.55, 3.3), (x + 0.55, 4.3)], arrow="<->", color=CRACK, width=1.6)
    words(c, x + 0.65, 3.8, ["this side", "gets longer", "first"], pos="right", colour=CRACK, line=0.36, gap=0)
    words(c, x, 0.7, "drawn far too bent", colour="mutedtext")
    says(c, 13.35, 0.18, "drawn; the two numbers are measured and computed")
