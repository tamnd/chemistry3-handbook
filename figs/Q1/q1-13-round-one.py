"""Q1, Chapter 13, fig:scf-round-one. Round 2 of HeH+ with all its numbers, from the old density to the new one."""
from _q1_13 import CARD, FIRST, FULL, KINETIC, ONE, SECOND, SQUARE, TOTAL, box, fock, lines, num, page, square

from chb.figlib import figure

P = [[0, 1], [1, 2]]


@figure("q1-13-round-one", size=(FULL, 2.7), kind="drawing",
        alt="A chain of four steps from left to right. The old table P with 1.7269, 0.2596 twice and 0.0390 makes the table F with minus 1.3903, minus 0.9731 twice and minus 0.7428. "
            "F gives the level minus 1.5044 and the ratio 2.58. They give the new table P with 1.3342, 0.5166 twice and 0.2000. Under the chain two strips show the electrons at the helium: 1.844 before the round and 1.567 after it.")
def chain(c):
    page(c, FULL, 2.7)
    f, (level, c1, c2, new) = fock(CARD, FIRST), SECOND
    assert [round(x, 4) for x in f] == [-1.3903, -0.9731, -0.7428] and round(level, 3) in (-1.504, -1.505) and round(c1 / c2, 2) == 2.58
    y, w, h = 5.1, 1.42, 0.85
    for x, values, title, colour, most in ((0.05, FIRST, r"\text{old }\mathsf P", SQUARE, 2.0), (3.86, f, r"\mathsf F", KINETIC, 1.5), (10.55, new, r"\text{new }\mathsf P", SQUARE, 2.0)):
        square(c, x, y, [[values[k] for k in row] for row in P], title, w=w, h=h, color=colour, most=most, small=False)
    box(c, 7.67, y - 2 * h, 9.6, y, color=ONE, k=0.9)
    c.label((8.63, 4.7), rf"\varepsilon = {num(-1.5044)}", pos="center", size="footnotesize", tick=True)
    c.label((8.63, 4.25), r"k = 2.58", pos="center", size="footnotesize", tick=True)
    c.label((8.63, 3.8), rf"c_2 = {num(c2, 3)}", pos="center", size="footnotesize", tick=True)
    for a, b, words in ((2.95, 3.8, "add"), (6.77, 7.61, "solve"), (9.67, 10.49, "square")):
        c.path([(a, y - h), (b, y - h)], color=TOTAL, width=1.3, arrow="->")
        c.text(((a + b) / 2, y - h), words, pos="above", gap=3, color="muted", size="footnotesize", tick=True)
    # the electrons at the two atoms, before and after
    s = CARD["S"]
    for (x, p, words) in ((0.15, FIRST, "before"), (7.75, new, "after")):
        at, wide = p[0] + p[1] * s, 5.4
        lines(c, x, 1.75, words + r", at He \ and at H", pos="right", color="muted")
        cut = x + wide * at / 2
        c.polygon([(x, 0.75), (cut, 0.75), (cut, 1.35), (x, 1.35)], color=None, fill="#A9BCF0")
        c.polygon([(cut, 0.75), (x + wide, 0.75), (x + wide, 1.35), (cut, 1.35)], color=None, fill="#F0C9A0")
        c.text((x + 0.1, 0.4), f"{at:.3f}", pos="right", gap=0)
        c.text((x + wide - 0.1, 0.4), f"{2 - at:.3f}", pos="left", gap=0)
    assert round(FIRST[0] + FIRST[1] * s, 3) == 1.844 and round(new[0] + new[1] * s, 3) == 1.567
    c.path([(5.85, 1.05), (7.45, 1.05)], color=TOTAL, width=1.3, arrow="->")
