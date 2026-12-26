"""M1, Chapter 5, fig:flr-pieces-are-exchanged. An alcohol end attacks a link of another chain; two chains stay two chains."""

from _m1_05 import ONE, TWO, end, page, words

from chb.figlib import FULL, figure

STEP = 0.62


def strokes(c, x, y, n, ink):
    for k in range(n):
        c.segment((x + k * STEP + 0.03, y), (x + (k + 1) * STEP - 0.03, y), color=ink, width=3.2)
    return x + n * STEP


@figure("m1-05-pieces-are-exchanged", size=(FULL, 2.45), kind="particles",
        alt="Top: a chain of ten strokes in one colour, and below it a chain of five strokes in another colour with an open end. An arrow goes from the open end to the link after the fourth stroke of the long chain. Bottom: a chain of four strokes with an open end, and a chain of eleven strokes, five in the second colour and six in the first one.")
def swap(c):
    page(c, FULL, 2.45)
    x, y = 3.2, 5.3
    x1 = strokes(c, x, y, 10, ONE)
    end(c, x, y, "amine")
    end(c, x1, y, "amine")
    cut = x + 4 * STEP
    b = strokes(c, cut - 0.25 - 5 * STEP, 4.15, 5, TWO)
    end(c, b - 5 * STEP, 4.15, "acid")
    end(c, b, 4.15, "amine")
    c.arrow((b + 0.05, 4.32), (cut, y - 0.12), color="ink", width=1.1)
    words(c, x1 + 0.4, y, "10 units", pos="right")
    words(c, b + 0.55, 4.15, "5 units", pos="right")
    c.arrow((6.4, 3.45), (6.4, 2.8), color="muted", width=1.2)
    a = strokes(c, x, 2.2, 4, ONE)
    end(c, x, 2.2, "amine")
    end(c, a, 2.2, "amine")
    words(c, a + 0.4, 2.2, "4 units", pos="right")
    s = cut - 0.25 - 5 * STEP
    m = strokes(c, s, 1.0, 5, TWO)
    e = strokes(c, m, 1.0, 6, ONE)
    end(c, s, 1.0, "acid")
    end(c, e, 1.0, "amine")
    words(c, e + 0.4, 1.0, "11 units", pos="right")
    assert 10 + 5 == 4 + 11
