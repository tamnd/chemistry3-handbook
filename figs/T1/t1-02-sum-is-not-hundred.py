"""T1, Chapter 2, Section 4. A label for a loaf, made for this book, and three reasons for a wrong sum."""

from _t1 import GREY, ROUND, page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 2.95
LINES = (("water", 38), ("starch and sugar", 44), ("  of which sugar", 3), ("protein", 8), ("fibre", 7), ("fat", 2), ("salt", 1))
assert sum(v for _, v in LINES) == 103 and sum(v for n, v in LINES if "which" not in n) == 100


@figure("t1-02-sum-is-not-hundred", size=(FULL, H), kind="drawing",
        alt="Left: a label for a loaf in percent: water 38, starch and sugar 44, of which sugar 3, protein 8, fibre 7, fat 2, salt 1, and the sum 103. The line of which sugar is marked. Right: three slips with reasons. 1: counted twice. 2: two wholes in one list. 3: rounded, 33 and 33 and 33 is 99.")
def way(c):
    page(c, FULL, H)
    card(c, 0.3, 0.2, 5.5, 7.3)
    words(c, 2.9, 6.95, "In 100 g of bread, g")
    c.segment((0.6, 6.6), (5.2, 6.6), width=0.8)
    for k, (n, v) in enumerate(LINES):
        y, ink = 6.2 - 0.66 * k, ROUND if "which" in n else "ink"
        words(c, 0.6 + (0.4 if "which" in n else 0), y, n.strip(), pos="right", colour=ink)
        words(c, 5.2, y, str(v), pos="left", colour=ink)
    c.segment((0.6, 1.8), (5.2, 1.8), width=0.8)
    words(c, 0.6, 1.4, "sum of all lines", pos="right")
    words(c, 5.2, 1.4, "103", pos="left")
    words(c, 2.9, 0.7, "How can that be?", colour="mutedtext")
    for k, (t, s) in enumerate((("counted twice", ["The sugar is a part of the 44."]), ("two wholes in one list", ["One share is of the loaf,", "one is of its dry part."]),
                                ("rounded", ["33 + 33 + 33 = 99"]))):
        y = 5.15 - 2.48 * k
        card(c, 6.1, y, 13.2, y + 2.15, None, ROUND if k == 0 else GREY)
        words(c, 6.65, y + 1.07, str(k + 1), size="large", colour="mutedtext")
        words(c, 10.0, y + 1.6, t)
        words(c, 10.0, y + 0.8, s, colour="mutedtext")
    c.path([(5.5, 6.2 - 0.66 * 2), (5.8, 6.2 - 0.66 * 2), (5.8, 6.2), (6.08, 6.2)], arrow="->", color=ROUND, width=1.1)
