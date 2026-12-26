"""P5, Chapter 12, fig:ftr-all-at-once. Eight colours, one after another and all together."""

from _p5_10 import FULL, GREY, W, figure, page, rect, say, says, tint

H = 2.9
INKS = ("#B91C1C", "#B45309", "#A16207", "#15803D", "#0F766E", "#1D4ED8", "#4338CA", "#6D28D9")


@figure("p5-12-why-all-at-once-wins", size=(FULL, H), kind="drawing",
        alt="Two blocks with eight rows, one row for each colour, against the time. In the upper block each colour has a filled piece in one eighth of the time, so that the pieces make a stair. In the lower block all eight rows are filled from the beginning to the end.")
def draw(c):
    page(c, FULL, H)
    x0, x1, h = 3.4, W - 0.4, 0.3
    step = (x1 - x0) / 8
    for y0, words, together in ((4.35, ["one colour", "after another"], False), (1.15, ["all colours", "together"], True)):
        for i, ink in enumerate(INKS):
            y = y0 + (7 - i) * (h + 0.03)
            rect(c, x0, y, x1, y + h, None, "#F1F3F6", 0)
            a, b = (x0, x1) if together else (x0 + i * step, x0 + (i + 1) * step)
            rect(c, a, y, b, y + h, None, tint(ink, 0.25), 0)
        say(c, 0.3, y0 + 1.5, words, pos="right")
    c.arrow((x0, 0.85), (x1, 0.85), color=GREY, width=1.0)
    say(c, x1, 0.4, "time", pos="left", color=GREY)
    says(c, 6.5, 0.4, "drawn, with eight colours")
