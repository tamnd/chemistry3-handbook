"""A3, Chapter 8, fig:ppr-three-plates. One mixture in three liquids."""

from _a3_08 import BROWN, model, oval, page, strip, words

from chb.figlib import FULL, figure

H = 2.8
PLATES = ((0.05,), (0.25, 0.45, 0.70), (0.93, 0.80))


@figure("a3-08-problem-three-plates", size=(FULL, H), kind="drawing",
        alt="Three plates of the same mixture. On plate 1 there is one long dark spot near the start line. On plate 2 there are three spots, at 0.25, 0.45 and "
            "0.70. On plate 3 there are two spots near the front.")
def plates(c):
    page(c, FULL, H)
    for k, places in enumerate(PLATES):
        x = 2.4 + 4.3 * k
        at = strip(c, x, 1.35, 2.0, 0.077, front=60, low=-7, high=67)
        for v in places:
            oval(c, x, at(60 * v), 0.34, 0.077 * (4.2 if k == 0 else 3.6 if v == 0.93 else 2.6), BROWN, 0.35)
        words(c, x, 0.4, f"plate {k + 1}, liquid {k + 1}")
    model(c, 13.3, 6.85)
