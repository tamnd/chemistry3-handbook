"""O1, Chapter 8, fig:sub-cancel. Ten molecules of one hand, one of them turned, and the units of rotation that are left."""

from _o1_08 import HAND, TURNED, page, tint, words

from chb.figlib import FULL, figure


def coin(c, x, y, turned, pale=False):
    """A molecule that pulls the light to the right (an arrow to the right) or to the left."""
    colour, s = (TURNED, -1) if turned else (HAND, 1)
    c.circle((x, y), 0.36, fill=tint(colour, 0.94 if pale else 0.72), color=colour, width=1.0 if not pale else 0.7)
    c.path([(x - s * 0.2, y), (x + s * 0.22, y)], color=colour, width=1.4, arrow="->")


@figure("o1-08-cancel-in-pairs", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of ten balls. In the upper row all ten have an arrow to the right: 10 units. In the lower row one ball has an arrow to the left. "
            "It stands beside a ball with an arrow to the right, a bracket joins the two, and they count 0. The eight others count 8 units.")
def cancel(c):
    page(c, FULL, 2.3)
    xs = [0.75 + 0.93 * k for k in range(10)]
    for x in xs:
        coin(c, x, 4.75, False)
    words(c, 10.0, 4.75, r"$10 \times 1 = 10$ units", HAND, "right")
    c.path([(xs[8] + 0.46, 4.2), (xs[8] + 0.46, 3.2)], color="ink", width=0.9, arrow="->")
    words(c, xs[8] + 0.1, 3.7, "one act turns one molecule", "ink", "left")
    for k, x in enumerate(xs):
        coin(c, x, 2.5, k == 9)
    left, right = xs[0] - 0.4, xs[7] + 0.4
    for a, b, t, colour in ((left, right, "eight units are left", HAND), (xs[8] - 0.4, xs[9] + 0.4, "cancel", "mutedtext")):
        c.path([(a, 1.95), (a, 1.75), (b, 1.75), (b, 1.95)], color="muted" if colour == "mutedtext" else colour, width=1.0)
        words(c, (a + b) / 2, 1.35, t, colour)
    words(c, 10.0, 2.5, r"$9 - 1 = 8$ units", HAND, "right")
    words(c, 6.7, 0.5, "An arrow to the right pulls the light one unit to the right.", "mutedtext")
