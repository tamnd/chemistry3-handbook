"""A2, Chapter 12, fig:hnd-glove. A right glove tells two hands apart, a paper bag does not."""

from _a2_12 import FULL, GREY, SKIN, cross, figure, glove, hook, page, tint, words

COLOURS = "real"
LEATHER = "#E3B77E"


def bag(c, x, y):
    """A paper bag from the front."""
    top = [(x + 1.15 - 0.23 * k, y + 2.9 + (0.12 if k % 2 else 0)) for k in range(11)]
    c.path([(x - 1.05, y), (x + 1.05, y), *top], closed=True, fill="#E8D9BE", color="ink", width=1.0)


@figure("a2-12-glove-test", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Two rows with two pictures each. Above: a right hand in a right glove, thumb in thumb, with a check mark, and a left hand on a right glove, where the thumb of "
            "the hand sticks out at the wrong side, with a cross. Below: a right hand in a paper bag and a left hand in a paper bag, both with a check mark.")
def test(c):
    page(c, FULL, 3.4)
    for k, m in enumerate((1, -1)):
        x = 4.2 + 5.9 * k
        glove(c, x, 4.95, 1, 1.5, fill=LEATHER)
        glove(c, x, 5.3, m, 1.15, fill=SKIN[m], cuff=None, width=1.4)
        (hook if m == 1 else cross)(c, x + 2.35, 6.5, 0.32)
        words(c, x, 4.55, ("right" if m == 1 else "left") + " hand, right glove")
        bag(c, x, 0.75)
        glove(c, x, 0.95, m, 1.15, fill=SKIN[m], cuff=None, width=1.4)
        hook(c, x + 2.35, 2.2, 0.32)
        words(c, x, 0.35, ("right" if m == 1 else "left") + " hand, paper bag")
    c.segment((0.2, 4.13), (13.2, 4.13), color=tint(GREY, 0.5), width=0.8)
    for y, a, b in ((6.7, "a tool with", "a hand"), (2.4, "a tool with", "no hand")):
        words(c, 0.2, y, a, "mutedtext", pos="right")
        words(c, 0.2, y - 0.42, b, "mutedtext", pos="right")
