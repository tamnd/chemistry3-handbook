"""M1, Chapter 4, fig:stg-two-diol-ends. Two chains that end with the diol become one chain, and a diol leaves."""

from _m1_04 import ONE, TWO, end, page, words

from chb.figlib import FULL, figure

STEP = 0.72


def strokes(c, x, y, kinds):
    """Units as thick strokes from x on. Gives the right side."""
    for k, ink in enumerate(kinds):
        c.segment((x + k * STEP + 0.03, y), (x + (k + 1) * STEP - 0.03, y), color=ink, width=3.2)
    return x + len(kinds) * STEP


@figure("m1-04-two-diol-ends", size=(FULL, 1.95), kind="particles",
        alt="Top: two chains with open ends, each of seven strokes in two colours that take turns; the last stroke on both sides is the diol. The last diol of the left chain is marked. Bottom: one chain with "
            "thirteen strokes, and one free diol with two open ends that goes up and away.")
def diol(c):
    page(c, FULL, 1.95)
    kinds = [TWO, ONE] * 3 + [TWO]
    for x in (0.9, 7.3):
        x1 = strokes(c, x, 3.7, kinds)
        end(c, x, 3.7, "amine")
        end(c, x1, 3.7, "amine")
    left = 0.9 + 6 * STEP
    c.rounded_rect(left - 0.02, 3.42, left + STEP + 0.18, 3.98, 0.1, color="ink", width=0.8, dash="dashed")
    words(c, left + 0.4, 4.4, "this diol leaves")
    c.arrow((6.6, 3.15), (6.6, 2.35), color="muted")
    x1 = strokes(c, 0.9, 1.3, kinds[:-1] + kinds)
    assert len(kinds[:-1] + kinds) == 13
    end(c, 0.9, 1.3, "amine")
    end(c, x1, 1.3, "amine")
    strokes(c, 11.6, 1.3, [TWO])
    end(c, 11.6, 1.3, "amine")
    end(c, 11.6 + STEP, 1.3, "amine")
    c.arrow((11.96, 1.6), (11.96, 2.5), color="muted")
    words(c, 11.96, 2.85, "to the pump")
    words(c, 11.96, 0.7, "one diol")
    words(c, 0.9 + 6.5 * STEP, 0.7, "one chain in the place of two")
