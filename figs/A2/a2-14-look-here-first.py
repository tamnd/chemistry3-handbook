"""A2, Chapter 14, fig:cld-look-here. The first line of a sheet, and what hangs on it. The lines below it are an ornament without numbers."""

from _a2 import GREY, MASS, page, tint
from _a2_14 import tex, words
from _a2_ideas import box, link

from chb.figlib import FULL, figure

H = 2.35


@figure("a2-14-look-here-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A sheet of a file. Its top line, with the formula, is large and in colour, and the lines of carbon and proton below it are grey. An arrow "
            "leads from the top line to three cards: how many atoms, how many rings and double bonds, and what is still missing.")
def look_here_first(c):
    page(c, FULL, H)
    c.polygon([(0.2, 0.2), (6.4, 0.2), (6.4, 5.75), (0.2, 5.75)], color="ink", width=0.8, fill="white")
    c.rounded_rect(0.45, 4.4, 6.15, 5.5, 0.08, color=MASS, width=1.8, fill=tint(MASS, 0.75))
    words(c, 3.3, 4.95, "\\Large " + tex("C5H8O"))
    for y, xs, say in ((2.75, (0.9, 2.3, 2.9, 5.3, 5.6), "carbon"), (0.85, (0.8, 2.6, 5.0, 5.3), "proton")):
        c.segment((0.6, y), (6.0, y), color=GREY, width=0.8)
        for k, x in enumerate(xs):
            c.segment((x, y), (x, y + (0.9, 0.6, 1.1, 0.8, 1.0)[k]), color=GREY, width=1.6)
        words(c, 3.3, y - 0.3, say, "mutedtext")
    top = box(c, 10.6, 4.95, 5.2, 1.0, "how many atoms of which kind", MASS, strong=True)
    mid = box(c, 10.6, 3.05, 5.2, 1.0, "how many rings and double bonds", MASS)
    low = box(c, 10.6, 1.15, 5.2, 1.0, "at each step: what is missing?", MASS)
    link(c, (3.3, 4.95, 5.7, 1.1), top, colour=MASS, width=1.6)
    link(c, top, mid, colour=MASS)
    link(c, mid, low, colour=MASS)
