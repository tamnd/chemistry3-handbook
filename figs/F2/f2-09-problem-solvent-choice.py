"""F2, Chapter 9, fig:tlc-problem-solvent-choice. The same two substances in three mixtures."""

from _f2_09_plate import WAY, page, plate

from chb.figlib import WIDE, figure

PLATES = (("(a)", "1 part in 10", 5, 8), ("(b)", "3 parts in 10", 18, 31), ("(c)", "8 parts in 10", 44, 47))
assert [[round(v / WAY, 2) for v in x[2:]] for x in PLATES] == [[0.10, 0.15], [0.35, 0.60], [0.85, 0.90]]


@figure("f2-09-problem-solvent-choice", size=(WIDE, 2.85), kind="apparatus",
        alt="Three plates with two spots each and the front at 52 millimetres. (a) With 1 part of ethyl acetate in 10 the spots are at 5 and 8. (b) With 3 parts in 10 they are at 18 and 31. (c) With 8 parts in 10 they are at 44 and 47.")
def solvent_choice(c):
    page(c, WIDE, 2.85)
    k = 0.068
    for i, (name, words, low, high) in enumerate(PLATES):
        x = 0.45 + 3.55 * i
        p = plate(c, (x, 1.45), k, w=28, spots=[(14, low, 0.9, 1.9), (14, high, 0.9, 1.9)])
        for y in (low, high):
            up = 0 if high - low > 6 else -1.6 if y == low else 1.4 if y < 20 else 0
            c.segment(p(17, y), (p(28, 0)[0] + 0.1, p(0, y + up)[1]), color="muted", width=0.6)
            c.text((p(28, 0)[0] + 0.15, p(0, y + up)[1]), str(y), pos="right", gap=0, size="footnotesize")
        c.text((p(28, 0)[0] + 0.15, p(0, WAY + 1.2)[1]), "52", pos="right", gap=0, size="footnotesize")
        c.text((p(14, 0)[0], 1.0), name, gap=0)
        c.text((p(14, 0)[0], 0.5), words, gap=0, size="footnotesize")
