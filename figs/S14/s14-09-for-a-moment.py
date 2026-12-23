"""S14, Chapter 9, fig:gec-for-a-moment. One atom of argon on average and in two moments."""

from _s14 import page
from _s14_09 import cloud

from chb.figlib import FULL, figure

THREE = ((2.25, 0.0, 0, 9, 9, "(a) on average"), (6.73, 0.75, 0, 8, 10, "(b) in one moment"), (11.2, 0.75, 180, 10, 8, "(c) in another moment"))
assert all(a + b == 18 for *_, a, b, _ in THREE)


@figure("s14-09-for-a-moment", size=(FULL, 1.95), kind="orbital",
        alt="Three clouds of one argon atom with a dashed line through the middle. (a) The cloud is even, with 9 electrons on each side. (b) The dark part is on the "
            "right: 8 electrons left, 10 right, with a plus sign at the left end and a minus sign at the right end. (c) The other way round: 10 left, 8 right.")
def moments(c):
    page(c, FULL, 1.95)
    for x, lean, turn, left, right, words in THREE:
        cloud(c, (x, 3.2), r=1.35, lean=lean, turn=turn)
        c.segment((x, 1.0), (x, 4.75), color="muted", width=0.8, dash="dashed")
        for n, s in ((left, -1), (right, 1)):
            c.text((x + 0.75 * s, 1.3), f"{n} e$^-$", color="ink")
        c.text((x, 0.45), words, size="small")
