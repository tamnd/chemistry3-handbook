"""F7, Chapter 1, fig:kal-error-pretty. A flower with five different petals, and a plain cross."""

from _f7 import SAME, TURN, page
from _f7_01 import DARK, PAPER, petals

from chb.figlib import WIDE, figure


@figure("f7-01-error-pretty-is-not-symmetrical", size=(WIDE, 2.1), kind="drawing",
        alt="Left, a flower with a yellow middle and five petals of five different lengths, with the words one move. Right, a plain cross with four equal arms, with the words eight moves.")
def pretty(c):
    page(c, WIDE, 2.1)
    sizes = (1.0, 0.72, 0.9, 0.6, 0.82)
    assert len(set(sizes)) == 5
    petals(c, (2.9, 3.0), 1.7, sizes)
    c.text((2.9, 0.45), "1 move", color=SAME)
    x, y, a, b = 7.9, 3.0, 0.42, 1.6
    c.path([(x + p, y + q) for p, q in ((-a, -b), (a, -b), (a, -a), (b, -a), (b, a), (a, a), (a, b), (-a, b), (-a, a), (-b, a), (-b, -a), (-a, -a))], closed=True, color=DARK, fill=PAPER, width=1.2)
    c.text((x, 0.45), "8 moves", color=TURN)
