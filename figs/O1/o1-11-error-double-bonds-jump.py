"""O1, Chapter 11, fig:cjg-error-jump. Two drawings of one cation: the wrong sign between them and the right one."""

from _o1 import both
from _o1_11 import RIGHT, WRONG, cross, hook, page, state, step, words

from chb.figlib import FULL, figure

H = 2.1


@figure("o1-11-error-double-bonds-jump", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows with the same two drawings of the but-3-en-2-yl cation. Above, two half arrows as between two substances, marked wrong. Below, one "
            "arrow with a head at each end, marked right.")
def jump(c):
    page(c, FULL, H)
    m = step("one-cation-two-drawings")
    for y, wrong, text in ((4.25, True, "two things that change places"), (1.6, False, "one thing, drawn twice")):
        d, _ = state(c, m, 1, 1.2, y, bond=0.95)
        x = d.box[2] + 0.3
        if wrong:
            both(c, (x, y), 0.9)
        else:
            c.arrow((x, y), (x + 0.9, y), color="ink", width=0.8, both=True)
        e, _ = state(c, m, 2, x + 1.25, y, bond=0.95)
        (cross if wrong else hook)(c, 0.55, y)
        words(c, 0.3, y - 1.05, text, WRONG if wrong else RIGHT, "right")
        assert e.box[2] < 13.2
