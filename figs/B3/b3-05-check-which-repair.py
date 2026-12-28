"""B3, Chapter 5, fig:dmg-check-which. a and d need way 1, b way 2 and c way 3."""

from _b3 import DNA, GREY, page
from _b3_01 import panel
from _b3_05 import HOT, PAIR, comb, number, tie, words
from chb.figlib import FULL, figure


@figure("b3-05-check-which-repair", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Above, four damaged places a to d. a: a sugar without a letter opposite T. b: a block of two T with a bump, in our skin. c: the same block in a bacterium in light. d: a U in a red frame opposite G. Below, three ways of repair: 1 cuts out one letter, 2 cuts out a piece of about thirty letters, 3 opens the block with blue light.")
def check_which_repair(c):
    page(c, FULL, 3.3)
    cases = (("a", "G_TC", "CTAG", ""), ("b", "ATTC", "TAAG", "in our skin"), ("c", "ATTC", "TAAG", "a bacterium in light"), ("d", "GAUC", "CTGG", ""))
    for k, (name, top, low, where) in enumerate(cases):
        x0 = 0.1 + 3.35 * k
        panel(c, x0, 3.85, x0 + 3.2, 8.25, GREY, 0.97)
        words(c, x0 + 0.35, 7.9, name)
        words(c, x0 + 1.6, 4.15, where, colour="mutedtext")
        x, y = x0 + 0.68, 4.85
        xs = comb(c, x, y + PAIR, top, up=False, ends=False, width=0.46, red=(2,) if k == 3 else ())
        comb(c, x, y, low, up=True, five="right", ends=False, width=0.46)
        if "TT" in top:
            tie(c, xs[1], xs[2], y + PAIR, up=False)
            c.path([(xs[1], y + PAIR + 0.14), ((xs[1] + xs[2]) / 2, y + PAIR + 0.5), (xs[2], y + PAIR + 0.14)], color=HOT, width=1.8, smooth=True)
    ways = (("cut out one letter,", "fill and close"), ("cut out about 30 letters,", "fill and close"), ("open the block", "with blue light"))
    for k, two in enumerate(ways):
        x0 = 0.1 + 4.5 * k
        panel(c, x0, 0.15, x0 + 4.3, 3.6, "#0F6868", 0.95)
        number(c, x0 + 0.42, 3.15, k + 1, "#0F6868")
        words(c, x0 + 2.15, 1.15, two[0])
        words(c, x0 + 2.15, 0.65, two[1])
        a, b, y = x0 + 0.7, x0 + 3.6, 2.2
        half = (0.16, 1.05, 0)[k]
        m = (a + b) / 2
        if half:
            for u, v in ((a, m - half), (m + half, b)):
                c.segment((u, y), (v, y), color=DNA, width=2.4)
            c.segment((m - half + 0.05, y + 0.4), (m + half - 0.05, y + 0.4), color=HOT, width=2.4)
        else:
            c.segment((a, y), (b, y), color=DNA, width=2.4)
            c.path([(m - 0.7, y + 0.95), (m - 0.45, y + 0.75), (m - 0.3, y + 0.9), (m, y + 0.2)], color="#2563EB", width=1.8, arrow="->")
        c.segment((a, y - 0.35), (b, y - 0.35), color=DNA, width=2.4)
