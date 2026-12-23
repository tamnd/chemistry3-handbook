"""O1, Chapter 9, fig:eli-wins. What "E2 wins" lets you expect, and what 100 molecules of 2-bromopropane do."""

from _o1_09 import GO, IN, RIGHT, WRONG, cross, hook, page, put_sk, table, words

from chb.figlib import FULL, figure

SHARE = next(int(r["alkene_percent"]) for r in table("elimination-1948", "strong-base-55") if r["bromide"] == "2-bromopropane")
assert SHARE == 79


@figure("o1-09-error-wins", size=(FULL, 2.45), kind="particles",
        alt="Two fields of 100 dots. Left, under the words E2 wins, all 100 dots are alkene; a red cross stands beside them. Right, found: 79 dots are alkene and 21 are ether; a green hook.")
def wins(c):
    page(c, FULL, 2.45)
    step = 0.4
    for x, n, say, colour in ((0.7, 100, "``E2 wins''", WRONG), (7.3, SHARE, "found at 55 °C", RIGHT)):
        for k in range(100):
            i, j = k % 10, k // 10
            c.circle((x + step * i, 5.0 - step * j), 0.14, fill=GO if k < n else IN, color=None)
        words(c, x + 4.5 * step, 5.7, say, colour)
        (cross if n == 100 else hook)(c, x + 4.5 * step + 1.75, 5.68, 0.17)
        put_sk(c, "propene", x + 4.25, 3.9, 0.6)
        words(c, x + 4.75, 3.05, str(n), GO)
        if n < 100:
            put_sk(c, "2-ethoxypropane", x + 4.05, 1.95, 0.5)
            words(c, x + 4.75, 1.15, str(100 - n), IN)
    words(c, 6.7, 0.35, "each dot is one molecule of 2-bromopropane", "mutedtext")
