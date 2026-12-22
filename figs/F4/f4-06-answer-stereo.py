"""F4, Chapter 6, fig:dep-answer-models. The wedge drawings of the five clay models of the problem."""

from _f4_06 import FIVE_MODELS, hand, page

from chb.figlib import FULL, figure


@figure("f4-06-answer-stereo", size=(FULL, 1.7), aspect="auto", kind="structure",
        alt="Five drawings with wedges, A to E, for the five clay models. Each has two plain lines, a full wedge for the ball in "
            "front and a broken wedge for the one behind. A and C are L-alanine, and B, D and E are D-alanine.")
def answer_stereo(c):
    page(c, FULL, 1.7, low=0.0)
    for k, (m, one, two, front, back, want) in enumerate(FIVE_MODELS):
        o = ((1.5, 4.1, 6.55, 9.45, 11.9)[k], 2.6)
        hand(c, o, {one: (m + 60, "-"), two: (m - 60, "-"), front: (m + 180 + 28, "w"), back: (m + 180 - 28, "h")}, want=want, size=0.82)
        c.text((o[0], 0.95), "ABCDE"[k])
        c.text((o[0], 0.4), f"{want}-alanine", color="mutedtext")
