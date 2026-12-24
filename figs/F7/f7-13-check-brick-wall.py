"""F7, Chapter 13, fig:wlp-check-bricks. Three ways to lay the same bricks."""

from _f7_13 import floor, page

from chb.figlib import FULL, figure


@figure("f7-13-check-brick-wall", size=(FULL, 1.75), kind="drawing",
        alt="Three framed walls of equal bricks. In A each brick stands exactly over the one below. In B each row is moved by a third of a brick. In C level and upright bricks meet at right angles.")
def f(c):
    page(c, FULL, 1.75)
    for k, (what, a) in enumerate((("stacked", 1.15), ("third", 1.15), ("herringbone", 0.42))):
        x = 0.15 + 4.48 * k
        floor(c, what, (x, 0.65, x + 4.2, 4.3), a, origin=(x + 0.12, 0.78), ground="#EEF1F5", width=0.6)
        c.text((x + 2.1, 0.3), "ABC"[k], size="small")
