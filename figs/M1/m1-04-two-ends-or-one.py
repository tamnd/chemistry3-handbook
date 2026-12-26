"""M1, Chapter 4, fig:stg-two-ends-or-one. Partners with one group and partners with two groups, after one link and after more."""

from _m1_04 import ONE, TWO, end, page, words

from chb.figlib import FULL, figure


def partner(c, x, y, kinds, colour, long=0.95):
    """One molecule: a stroke with a free end at each side; None is a side that cannot join."""
    c.segment((x, y), (x + long, y), color=colour, width=3.2)
    for s, k in zip((x, x + long), kinds, strict=True):
        if k:
            end(c, s, y, k)
        else:
            c.segment((s, y - 0.16), (s, y + 0.16), color=colour, width=2.0)


@figure("m1-04-two-ends-or-one", size=(FULL, 2.3), kind="particles",
        alt="Left column, one group each: a stroke with one full end meets a stroke with one open end. After the link the piece has two flat ends, and nothing more can join. Right column, "
            "two groups each: after the first link a full end and an open end are free. After the next link two ends are free again, and dots say that it goes on.")
def two(c):
    page(c, FULL, 2.3)
    for x, head in ((2.9, "one group each"), (9.5, "two groups each")):
        words(c, x, 5.45, head)
    c.segment((6.05, 0.4), (6.05, 5.6), color="light", width=0.8)
    # left: one group each
    partner(c, 1.45, 4.5, (None, "acid"), ONE)
    partner(c, 3.45, 4.5, ("amine", None), TWO)
    c.arrow((2.9, 4.05), (2.9, 3.35), color="muted")
    c.segment((1.95, 2.9), (2.9, 2.9), color=ONE, width=3.2)
    c.segment((2.95, 2.9), (3.9, 2.9), color=TWO, width=3.2)
    for s, k in ((1.95, ONE), (3.9, TWO)):
        c.segment((s, 2.74), (s, 3.06), color=k, width=2.0)
    words(c, 2.9, 1.6, "nothing left that can join")
    # right: two groups each
    partner(c, 8.05, 4.5, ("acid", "acid"), ONE)
    partner(c, 10.05, 4.5, ("amine", "amine"), TWO)
    for y, n in ((2.9, 2), (1.3, 3)):
        c.arrow((9.5, y + 1.15), (9.5, y + 0.45), color="muted")
        x0 = 9.5 - n * 0.98 / 2
        for k in range(n):
            c.segment((x0 + 0.98 * k + 0.02, y), (x0 + 0.98 * (k + 1) - 0.02, y), color=(ONE, TWO)[k % 2], width=3.2)
        end(c, x0, y, "acid")
        end(c, x0 + 0.98 * n, y, "amine" if n == 2 else "acid")
    words(c, 9.5, 0.55, "two free ends after each link")
