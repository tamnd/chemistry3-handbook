"""A3, Chapter 8, fig:ppr-answer-plates. The same plates with the three substances in colours and joined by lines."""

from _a3_08 import FIRST, SECOND, THIRD, model, oval, page, strip, words

from chb.figlib import FULL, figure

H = 2.8
PLACES = ((0.035, 0.25, 0.80), (0.05, 0.45, 0.92), (0.065, 0.70, 0.94))


@figure("a3-08-answer-three-plates", size=(FULL, H), kind="drawing",
        alt="The three plates again, now with a colour for each substance. On plate 1 all three lie over each other near the start line. On plate 2 they stand "
            "apart. On plate 3 two of them lie in the upper spot and one just below it. Dashed lines join the same substance from plate to plate.")
def answer(c):
    page(c, FULL, H)
    x = lambda k: 2.4 + 4.3 * k
    at = [strip(c, x(k), 1.35, 2.0, 0.077, front=60, low=-7, high=67) for k in range(3)]
    for places, ink in zip(PLACES, (FIRST, THIRD, SECOND), strict=True):
        for k in (0, 1):
            c.segment((x(k) + 0.4, at[k](60 * places[k])), (x(k + 1) - 0.4, at[k + 1](60 * places[k + 1])), color=ink, width=1.0, dash="dashed")
        for k, v in enumerate(places):
            oval(c, x(k), at[k](60 * v), 0.34, 0.2, ink, 0.35)
    for k, t in enumerate(("no way to part", "they have parted", "no time to part")):
        words(c, x(k), 0.4, t)
    model(c, 13.3, 6.85)
