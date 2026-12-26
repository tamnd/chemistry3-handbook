"""F6, Chapter 8, fig:smo-ethene. Ethene with its four places, and three empty drawings."""

from _f6_08 import FULL, GREY, INK, SOURCE, canvas, card, figure, mark, say


def ethene(c, x, y, words, colour=INK, r=0.24):
    """Two carbon atoms with a double bond and four places."""
    a, b = (x - 0.55, y), (x + 0.55, y)
    for v in (0.07, -0.07):
        c.segment((a[0], y + v), (b[0], y + v), color=colour, width=1.2)
    for (u, v), w in zip(((-1.15, 0.8), (-1.15, -0.8), (1.15, 0.8), (1.15, -0.8)), words, strict=True):
        c.segment((x - 0.55 if u < 0 else x + 0.55, y), (x + u, y + v), color=colour, width=1.2)
        mark(c, x + u, y + v, w, r, size="footnotesize")
    for q in (a, b):
        mark(c, *q, "C", r, size="footnotesize")


@figure("f6-08-problem-ethene-count", size=(FULL, 1.4), aspect="auto", kind="drawing",
        alt="Left: ethene, two carbon atoms with a double bond and four H. Right: three frames, each with two carbon atoms and four empty places.")
def room(c):
    canvas(c, FULL, 1.4)
    ethene(c, 1.7, 2.0, "HHHH")
    say(c, 1.7, 0.5, "ethene", color=SOURCE)
    for k in range(3):
        x = 5.35 + 3.25 * k
        card(c, x - 1.55, 0.1, x + 1.5, 3.4, GREY, 1.0)
        ethene(c, x, 2.0, ("", "", "", ""), colour=GREY)
        say(c, x, 0.5, f"form {k + 1}", color=GREY)
