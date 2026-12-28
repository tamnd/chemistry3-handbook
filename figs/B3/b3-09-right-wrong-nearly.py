"""B3, Chapter 9, fig:rbs-nearly. One word and three transfer RNAs: right, nearly right and wrong, with the first pair as a molecule."""

import importlib

import _b3_02 as two
from _b3 import EDGE, RNA, cross, hook, page, tint
from _b3_01 import lines, panel, words
from _b3_09 import RIGHTS, WRONGS
from _b3_strand import FILL, SIGN
from chb.figlib import FULL, figure

slide = importlib.import_module("b3-08-one-word-many-partners").slide
S = 0.42


def strip(c, x, y, word, partner, fit):
    for k in range(3):
        u = x + (k - 1) * 0.62
        for v, a in ((y + 0.62, partner[k]), (y - 0.62, word[k])):
            c.polygon([(u - 0.24, v - 0.24), (u + 0.24, v - 0.24), (u + 0.24, v + 0.24), (u - 0.24, v + 0.24)], fill=FILL[a], color="white", width=0.7)
            words(c, u, v, a, colour=SIGN[a])
        if fit[k] == "+":
            hook(c, u, y, 0.14, colour=RIGHTS)
        elif fit[k] == "-":
            cross(c, u, y, 0.12)
        else:
            words(c, u, y, "?", colour=EDGE)


def pair(c, x, y, a, b, links, shift):
    """a belongs to the transfer RNA and stands at the left, b to the message."""
    dx, dy = shift
    half = 5.37 * S
    for u in (-1, 1):
        c.segment((x + u * half, y - 1.35), (x + u * half, y + 1.55), color="#94A3B8", width=1.0, dash="dashed")
    p = two.base(c, a, two.frame((x, y), S, False, (-dx / 2, dy / 2)), tint(FILL[a], 0.6), room=0.135)
    q = two.base(c, b, two.frame((x, y), S, True, (dx / 2, dy / 2)), tint(FILL[b], 0.6), room=0.135)
    for m, n in links:
        two.dots(c, p[m], q[n], a=0.12, b=0.12)
    for at in (p, q):
        c.circle(at["C1'"], 0.08, fill="#475569", color="white", width=0.6)


@figure("b3-09-right-wrong-nearly", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="The word U U C with three transfer RNAs. The right one makes three pairs. The nearly right one makes two pairs and has a G against the first U, and this pair has two hydrogen bonds and is a little shifted. The wrong one makes only one pair.")
def nearly(c):
    page(c, FULL, 3.4)
    for x0, w, title, name, partner, fit, ink in ((0.06, 4.9, "right", "carries Phe", "AAG", "+++", RIGHTS), (5.06, 4.9, "nearly right", "carries Leu", "GAG", "?++", "#A16207"), (10.06, 3.34, "wrong", "carries Ala", "CGG", "--+", WRONGS)):
        panel(c, x0, 0.1, x0 + w, 8.5, ink, 0.96)
        m = x0 + w / 2
        words(c, m, 8.1, title, colour=ink)
        words(c, m, 7.55, name, colour="mutedtext")
        strip(c, m, 6.2, "UUC", partner, fit)
    two.ATOMS["A"]
    pair(c, 2.51, 3.0, "A", "U", (("HN6", "O4"), ("N1", "HN3")), (0, 0))
    pair(c, 7.51, 3.0, "G", "U", (("O6", "HN3"), ("HN1", "O2")), slide())
    words(c, 2.51, 0.5, "the first pair")
    words(c, 7.51, 0.5, "the first pair, shifted")
    lines(c, 11.73, 3.5, ["two of three", "do not fit:", "it leaves", "at once"])
    _ = RNA
