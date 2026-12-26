"""O3, Chapter 14: tertiary relatives."""

from _o3_14 import factors, places
from _o3_14_draw import FULL, page, A, B, cage, ENDO, EXO, lines, math, OUT, tint, words, figure


@figure("o3-14-tertiary-relatives", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two pairs of rates. For the pair without a methyl group exo is 280 times as fast as endo. For the pair with a "
            "methyl group on C2 exo is 885 times as fast. The second bar is longer.")
def tertiary_relatives(c):
    page(c, FULL, 2.6)
    f = factors()
    P = places("norbornane")
    at = lambda v: 5.6 + 2.2 * math.log10(v)
    for y, v, who, say, ink, me in ((4.9, 280, ["the pair of", "the quarrel"], "280", B, False), (2.2, 885, ["with a methyl group", "on C2"], "885", A, True)):
        cage(c, P, (1.75, y), 0.55, names=" " * 7, guests=[(1, EXO, "X", OUT)] + ([(1, ENDO, "Me", A)] if me else []))
        c.polygon([(5.6, y - 0.32), (at(v), y - 0.32), (at(v), y + 0.32), (5.6, y + 0.32)], fill=tint(ink, 0.45), color=ink, width=0.9)
        words(c, at(v) + 0.15, y, say, ink, "right")
        lines(c, 5.6, y + 0.95, [" ".join(who)], "ink", "right")
    c.segment((5.6, 1.1), (at(1000), 1.1), color="ink", width=0.8)
    for e in range(4):
        c.segment((at(10 ** e), 1.1), (at(10 ** e), 0.98), color="ink", width=0.7)
        words(c, at(10 ** e), 0.72, f"{10 ** e:,}", "mutedtext")
    words(c, at(31.6), 0.25, r"how many times \textit{exo} is faster than \textit{endo}")
