"""O1, Chapter 7, fig:hil-guess-from-the-intermediate. Three thoughts from the order of the cations to the order of the rates."""

from _o1_07 import HILL, WARM, page

from _o1_ideas import box, link
from chb.figlib import FULL, figure

BOXES = (("the cation", "costs less"), ("its valley", "lies lower"), ("the pass", "lies lower"), ("the bromide", "reacts faster"))
DOUBTS = (("Is it true in", "water, too?"), ("Is the pass", "a late one?"), ("Is this the", "only way?"))


@figure("o1-07-guess-from-the-intermediate", size=(FULL, 1.7), kind="drawing",
        alt="Four boxes in a row with arrows: the cation costs less, its valley lies lower, the pass lies lower, the bromide reacts faster. Under each arrow stands a doubt: Is it true "
            "in water, too? Is the pass a late one? Is this the only way?")
def chain(c):
    page(c, FULL, 1.7)
    at = [box(c, 1.3 + 3.62 * n, 3.1, 2.4, 1.3, t, colour=HILL) for n, t in enumerate(BOXES)]
    for n, (a, b) in enumerate(zip(at, at[1:], strict=False)):
        link(c, a, b, str(n + 1), colour="ink", width=1.3)
        x = (a[0] + b[0]) / 2
        c.segment((x, 2.95), (x, 1.75), color=WARM, width=0.6, dash="dotted")
        for k, t in enumerate(DOUBTS[n]):
            c.text((x, 1.4 - 0.43 * k), t, pos="center", color=WARM)
