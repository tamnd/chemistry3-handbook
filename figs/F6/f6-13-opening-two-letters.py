"""F6, Chapter 13, fig:nmt-opening. One lump of rubber on a desk, and two sheets of paper with two opinions."""

from _f6_13 import FULL, GREY, INK, PIECE, WOOD, bold, figure, page, paper, say, smooth, tint


@figure("f6-13-opening-two-letters", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="A desk with a dark lump of rubber in the middle. Left a sheet: organic molecules with molecular weight exceeding 5,000 do not exist. Purify your products. Right a sheet: a molecule is the smallest particle in which "
            "all the atoms are linked by chief valences. Under the lump stands a question mark.")
def opening(c):
    page(c, FULL, 2.7)
    c.polygon([(0.0, 0.0), (13.46, 0.0), (12.9, 1.75), (0.56, 1.75)], color=WOOD, fill=tint(WOOD, 0.75), width=1.0)
    paper(c, 0.15, 1.3, 5.6, 5.8, ["``organic molecules with", "molecular weight exceeding", "5,000 do not exist.", "Purify your products", "such as rubber''"], "as a paper of 2020 quotes it", lead=0.55, size="small")
    paper(c, 7.86, 1.3, 13.31, 5.8, ["``a molecule is the", "smallest particle in which", "all the atoms are linked", "by chief valences''", ""], "the lecture of 1953, page 403", lead=0.55, size="small")
    say(c, 2.87, 6.3, bold("Heinrich Wieland"), size="small")
    say(c, 10.58, 6.3, bold("Hermann Staudinger"), size="small")
    lump = [(5.75, 1.0), (6.1, 0.65), (6.9, 0.6), (7.5, 0.85), (7.7, 1.35), (7.45, 1.95), (6.95, 2.2), (6.4, 2.12), (5.95, 1.75), (5.72, 1.35)]
    lump = smooth([*lump, lump[0]], 5)
    c.polygon(lump, color=INK, fill=tint(PIECE, 0.35), width=1.4)
    c.path(smooth([(6.1, 1.6), (6.45, 1.8), (6.9, 1.78)]), color=tint(PIECE, 0.7), width=1.6)
    say(c, 6.73, 3.2, bold("?"), size="Large")
    say(c, 6.73, 2.6, "rubber", color=GREY)
    say(c, 6.73, 0.28, "Zurich, 1920", color=GREY)
