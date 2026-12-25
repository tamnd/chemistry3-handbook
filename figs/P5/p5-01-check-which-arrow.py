"""P5, Chapter 1, fig:wlt-check-which-arrow. Four states and four arrows."""

from _p5_01 import FULL, figure, page, say

H = 2.1
ARROWS = (("A", 0, 2), ("B", 1, 3), ("C", 0, 3), ("D", 2, 0))


@figure("p5-01-check-which-arrow", size=(FULL, H), kind="drawing",
        alt="Four levels at 0, 1000, 2000 and 3000. Arrow A goes from 0 up to 2000, arrow B from 1000 up to 3000, arrow C from 0 up to 3000, and arrow D from 2000 down to 0.")
def draw(c):
    page(c, FULL, H)
    for k in range(4):
        y = 0.4 + 1.45 * k
        c.segment((2.6, y), (10.6, y), width=1.3)
        say(c, 10.75, y, f"{1000 * k}", size="normalsize")
    for k, (name, a, b) in enumerate(ARROWS):
        x = 3.6 + 1.95 * k
        c.arrow((x, 0.4 + 1.45 * a), (x, 0.4 + 1.45 * b), color="accent", width=1.5)
        say(c, x + 0.12, 0.4 + 1.45 * (a + b) / 2 + (0.45 if (a + b) % 2 == 0 else 0), name, color="accent", size="normalsize")
