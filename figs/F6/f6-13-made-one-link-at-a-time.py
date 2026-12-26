"""F6, Chapter 13, fig:nmt-links. Pieces with two hooks: row after row the chain gets longer by the same known join."""

from _f6_13 import FULL, GREY, MARK, PIECE, SOURCE, bold, box, figure, page, say, tint

ROWS = (1, 2, 3, 5, 9, 14)


@figure("f6-13-made-one-link-at-a-time", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Six rows of oval pieces with a hook at each end. The rows have 1, 2, 3, 5, 9 and 14 pieces. Where two hooks grip each other stands a violet dot. Every row still has one free hook at each end. The last row runs out at the "
            "right edge, and dots say that it goes on.")
def links(c):
    page(c, FULL, 2.45)
    step = 0.8
    for r, n in enumerate(ROWS):
        y = 5.45 - 0.98 * r
        say(c, 0.75, y, bold(str(n)), pos="left", color=SOURCE, size="small")
        for k in range(n):
            x = 1.45 + step * k
            c.rounded_rect(x, y - 0.16, x + 0.5, y + 0.16, 0.14, color=PIECE, fill=tint(PIECE, 0.6), width=1.0)
            for u, d in ((x, -1), (x + 0.5, 1)):
                c.segment((u, y), (u + 0.15 * d, y), color=PIECE, width=1.8)
            if k:
                c.circle((x - 0.15, y), 0.1, color=MARK, fill=MARK, width=0.4)
        end = 1.45 + step * n - 0.15
        for u, d in ((1.3, -1), (end, 1)):
            c.path([(u, y), (u + 0.09 * d, y + 0.09), (u + 0.02 * d, y + 0.2)], color=PIECE, width=1.8)
    say(c, 12.95, 5.45 - 0.98 * 5, r"\dots", pos="right")
    box(c, 6.7, 4.2, 13.3, 6.05, GREY, "white", 0.7)
    c.circle((7.05, 5.65), 0.1, color=MARK, fill=MARK, width=0.4)
    say(c, 7.35, 5.65, ["a join, each time the same reaction", "from the schoolbook. The two ends", "are free, so the next piece can come."], pos="right")
    say(c, 0.05, 6.0, "pieces", pos="right", color=GREY)
