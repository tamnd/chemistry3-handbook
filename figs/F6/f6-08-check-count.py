"""F6, Chapter 8, fig:smo-check-count. A flat ring of four equal places and an empty table."""

from _f6_08 import FULL, GREY, SOURCE, canvas, card, corners, figure, say


@figure("f6-08-check-count", size=(FULL, 1.15), aspect="auto", kind="drawing",
        alt="A square ring with four places, numbered 1 to 4. Beside it is a table with five empty fields: one mark, two marks, three marks, four marks, and red and blue.")
def four(c):
    canvas(c, FULL, 1.15)
    x, y = 1.35, 1.46
    p = corners(x, y, 1.0, 4)
    p = [(x + (u - x) * 0.707 + (v - y) * 0.707, y - (u - x) * 0.707 + (v - y) * 0.707) for u, v in p]
    c.path(p, closed=True, color="ink", width=1.5)
    for k, q in enumerate(p):
        c.circle(q, 0.17, n=30, color="ink", fill="white", width=1.0)
        say(c, *q, str(k + 1), color=GREY, size="scriptsize")
    for k, words in enumerate(("one mark", "two", "three", "four", "red and blue")):
        u = 4.35 + 2.0 * k
        say(c, u, 2.3, words)
        card(c, u - 0.75, 0.55, u + 0.75, 1.85, SOURCE, 1.0)
