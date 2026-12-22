"""F1, Chapter 9, fig:eig-chain-three-views. The chain in a flask, as dots, and as a table; the counts are the expected ones."""

from _f1_09 import CHAIN_WORDS, FIRST, SECOND, THIRD, flask, matrix

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

TIMES = (0, 9, 30)
YELLOW = "#D9A300"
COUNT = [[round(v) for v in flask(t)] for t in TIMES]
assert COUNT == [[100, 0, 0], [17, 63, 20], [0, 29, 70]] or print(COUNT)


@figure("f1-09-chain-three-views", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="Three views of a chain A to B to C at 0, 9 and 30 minutes. What you see: a clear glass, a strong yellow one and a pale yellow one. "
            "What the particles do: 100 dots, first all A, then mostly B, then mostly C. What the symbols say: the table of slopes with "
            "its three columns.")
def chain_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    for i, t in enumerate(TIMES):
        y = 6.95 - 3.05 * i
        b = COUNT[i][1] / 100
        see.path([(5.2, y + 2.2), (5.2, y), (7.8, y), (7.8, y + 2.2)], width=1.2)
        see.path([(5.24, y + 1.7), (5.24, y + 0.05), (7.76, y + 0.05), (7.76, y + 1.7)], closed=True, color=None,
                 fill=tint(YELLOW, 1 - 0.9 * b) if b else "#EEF4F8")
        see.text((1.0, y + 1.0), f"{t} min", pos="right", gap=0)
        kinds = [k for k, n in zip("ABC", COUNT[i], strict=True) for _ in range(n)]
        kinds += ["C"] * (100 - len(kinds))
        for j in range(100):                           # step 37 spreads the kinds over the field
            s = kinds[j * 37 % 100]
            p = (0.8 + 0.44 * (j % 20), y + 0.25 + 0.44 * (j // 20))
            ink = {"A": FIRST, "B": SECOND, "C": THIRD}[s]
            do.circle(p, 0.16, width=0.7, color=ink, fill=ink if s != "C" else "white")
    for s, x, k in (("A", 2.0, FIRST), ("B", 5.0, SECOND), ("C", 8.0, THIRD)):
        do.text((x, 9.55), s, pos="center", gap=0, color=k)
    matrix(symbols, (5, 5.4), CHAIN_WORDS, (FIRST, SECOND, THIRD), dx=2.8, dy=1.5)
    for x, s, k in ((2.2, "A", FIRST), (5.0, "B", SECOND), (7.8, "C", THIRD)):
        symbols.text((x, 8.4), s, pos="center", gap=0, color=k)
    symbols.text((5, 2.0), "slopes, per minute", pos="center", gap=0, color="muted")
    for c in (see, do, symbols):
        c.fixed = 0
