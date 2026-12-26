"""O2, Chapter 10, fig:dir-which-first, the still picture: a tert-butyl and a benzoyl group in both orders. The moving picture is interactive/which-first."""

from _o2 import cross, page
from _o2_10 import CENTRE, GREY, IN, OUT, Ring, arrow, benzoyl, say, tint, umbrella

from chb.figlib import FULL, figure

H = 3.3
B = 0.45
PAIRS = ("Br and benzoyl", "Br and SO$_3$H", r"\textit{tert}-butyl and Br", r"\textit{tert}-butyl and benzoyl")


@figure("o2-10-which-first", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four pairs of groups to choose from, with tert-butyl and benzoyl chosen. The upper way, tert-butyl first and then benzoyl, ends at a ring with both groups opposite each other. The lower way, benzoyl first, stops at a red cross: the ring is too slow for an alkyl cation.")
def first(c):
    page(c, FULL, H)
    for k, (words, x, wide) in enumerate(zip(PAIRS, (0.1, 3.0, 5.8, 9.0), (2.75, 2.65, 3.05, 4.3), strict=True)):
        on = k == 3
        c.rounded_rect(x, 7.75, x + wide, 8.25, 0.1, color=CENTRE if on else GREY, width=1.4 if on else 0.6, fill=tint(CENTRE, 0.85) if on else "white")
        say(c, x + wide / 2, 8.0, words, "ink" if on else GREY)
    for y, up in ((5.1, True), (1.5, False)):
        Ring(c, 0.8, y, B)
        arrow(c, (1.5, y), (3.4, y), r"\textit{tert}-butyl" if up else "benzoyl")
        r = Ring(c, 4.4, y, B)
        if up:
            umbrella(c, r, 1, IN)
        else:
            benzoyl(c, r, 1, colour=OUT)
        arrow(c, (6.1, y), (8.0, y), "benzoyl" if up else r"\textit{tert}-butyl", dash="solid" if up else "dashed")
        if up:
            r = Ring(c, 9.2, y, B)
            umbrella(c, r, 4, IN)
            benzoyl(c, r, 1, colour=OUT)
            say(c, 11.2, y - 0.1, "opposite", pos="right")
        else:
            cross(c, 8.6, y, 0.26)
            say(c, 9.2, y + 0.25, "stop: this ring is too slow", pos="right")
            say(c, 9.2, y - 0.25, "for an alkyl cation", pos="right")
    c.segment((0.1, 3.35), (13.3, 3.35), color="light", width=0.8)
