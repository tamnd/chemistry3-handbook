"""P5, Chapter 1, fig:wlt-check-more-light. One gas and two lamps, twice."""

from _p5_01 import FULL, JUMP, WRONG, Frame, figure, gauss, page, say, says

H = 2.8
LINES = ((0.3, 0.55), (0.62, 0.85))                                 # places and absorbances


def share(x):
    return 10 ** -sum(a * gauss(x, m, 0.07) for m, a in LINES)


@figure("p5-01-check-more-light", size=(FULL, H), kind="graph",
        alt="Two pictures, A and B, with two curves each. In A the curves run at the heights 1 and 2, and each has two dips at the same places. In B the two curves lie on each other near the top, with the same two dips.")
def draw(c):
    page(c, FULL, H)
    for k, (name, lamps, words) in enumerate((("A", (1.0, 2.0), "light behind the tube"), ("B", (1.0, 1.0), "share that passes"))):
        x = 0.7 + 6.9 * k
        f = Frame(c, (0, 1), (0, 2.2 if k == 0 else 1.1), (x, 0.95, x + 5.5, 5.4))
        f.axes("", "", xticks=(), yticks=(0, 1, 2) if k == 0 else (0, 0.5, 1), over=(0.25, 0.2))
        for lamp_, colour, dash, wide in zip(lamps, (JUMP, WRONG), ("solid", "dashed"), (2.2, 1.2), strict=True):
            f.curve(lambda u, s=lamp_: s * share(u), 0, 1, color=colour, width=wide, dash=dash)
        say(c, x - 0.6, 6.75, name, size="normalsize")
        say(c, x, 6.75, words, color="mutedtext")
        say(c, x + 5.75, 0.45, "more energy", pos="left", color="mutedtext")
    for x, colour, dash, wide, words in ((4.6, JUMP, "solid", 2.2, "one lamp"), (7.6, WRONG, "dashed", 1.2, "a lamp twice as bright")):
        c.segment((x, 6.1), (x + 0.8, 6.1), color=colour, width=wide, dash=dash)
        say(c, x + 0.95, 6.1, words, color=colour)
    says(c, 0.6, 0.15, "invented", pos="right")
