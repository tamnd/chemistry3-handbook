"""F2, Chapter 9, fig:tlc-front-forgotten. The front marked at once, and guessed on a dry strip."""

from _f2_09 import BLUE, FRONT, HIGH, LOW, PENCIL, YELLOW, page, strip

from chb.figlib import WIDE, figure

GUESS = 48
assert round(LOW / GUESS, 2) == 0.27 and HIGH / GUESS == 0.75 and round(FRONT / GUESS, 3) == 1.083


@figure("f2-09-front-forgotten", size=(WIDE, 2.5), kind="apparatus",
        alt="Two strips with the same two spots. On the first, still wet, a pencil line marks the front at 52 millimetres. The second is dry, no wet edge is to be seen, and a line with a question mark stands at 48 millimetres.")
def front_forgotten(c):
    page(c, WIDE, 2.5)
    k = 0.062
    for i, x in enumerate((1.6, 6.6)):
        spots = [(13, LOW, YELLOW, 3.6), (13, HIGH, BLUE, 3.6)]
        p = strip(c, (x, 0.75), k, w=26, h=84, start=16, front=FRONT if i == 0 else None, spots=spots, mark=False)
        y = FRONT if i == 0 else GUESS
        c.segment(p(1.5, y), p(24.5, y), color=PENCIL if i == 0 else "accent", width=1.1, dash="solid" if i == 0 else "dashed")
        c.text((p(27.2, 0)[0], p(0, y)[1]), "front: 52 mm" if i == 0 else "front: 48 mm?", pos="right", gap=0, size="footnotesize")
        for u, v in ((LOW, (0.25, 0.27)[i]), (HIGH, (0.69, 0.75)[i])):
            c.text((p(27.2, 0)[0], p(0, u)[1]), f"{v:.2f}", pos="right", gap=0, size="footnotesize")
        c.text((x + 13 * k, 0.3), ("(a) wet, marked", "(b) dry, guessed")[i], gap=0)
