"""B2, Chapter 10, fig:rsp-check-pumps. Four pumps that somebody has drawn."""

from _b2_10 import PROTON, SMALL, lock, page, proton, say, wall
from chb.figlib import FULL, figure

H = 3.1


@figure("b2-10-check-pumps", size=(FULL, H), kind="drawing",
        alt="Four rows of two pictures, A, B, C and D, each with a pump in a wall and more hydrogen ions outside, above, than inside. A: the ion "
            "comes in from inside, and leaves to the outside. B: both gates are open at once. C: the ion comes in from outside and leaves to the "
            "inside. D: the ion comes from inside, and later the upper gate is open, but the ion stays, held firmly.")
def draw(c):
    page(c, FULL, H)
    crowd = ((-1.2, 6.55), (-0.62, 6.75), (0.0, 6.6), (0.62, 6.75), (1.2, 6.55))
    for k, w in enumerate("ABCD"):
        x = 1.85 + 3.3 * k
        say(c, x, 7.4, r"\textbf{" + w + "}")
        wall(c, x - 1.5, x + 1.5, 3.15, 4.15, 0.09)
        for u, v in crowd:
            proton(c, x + u, v, 0.14)
        proton(c, x - 0.95 if w != "C" else x - 0.95, 1.25, 0.14)
        if w == "B":
            lock(c, x, 3.65, True, True, True, 1.3, 2.4)
            c.arrow((x + 0.12, 5.7), (x + 0.12, 5.0), color=PROTON, width=1.4)
            c.arrow((x - 0.12, 5.0), (x - 0.12, 5.7), color=PROTON, width=1.4)
            c.arrow((x + 0.12, 2.3), (x + 0.12, 1.6), color=PROTON, width=1.4)
            c.arrow((x - 0.12, 1.6), (x - 0.12, 2.3), color=PROTON, width=1.4)
            say(c, x, 0.55, "always so", size=SMALL)
            continue
        for j, u in enumerate((-0.72, 0.72)):
            up = (j == 1) != (w == "C")
            lock(c, x + u, 3.65, up, not up, j == 0 or w == "D", 1.05, 2.4)
            end = 1 if up else -1
            base = 3.65 + end * 1.35
            if j == 0:
                c.arrow((x + u, base + end * 0.7), (x + u, base), color=PROTON, width=1.4)
            elif w != "D":
                c.arrow((x + u, base), (x + u, base + end * 0.7), color=PROTON, width=1.4)
        say(c, x - 0.72, 0.55, "first", size=SMALL)
        say(c, x + 0.72, 0.55, "then", size=SMALL)
        if w == "D":
            say(c, x + 0.72, 5.3, "held", size=SMALL)
