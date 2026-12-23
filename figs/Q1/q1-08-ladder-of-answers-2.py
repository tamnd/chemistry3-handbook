"""Q1, Chapter 8, fig:hli-ladder-of-answers-2. The first three answers for helium and the measured value."""

from _q1_08 import FIXED, INK, MOST, NONE, SEEN, SIZE, TOTAL, frame, level, page, text, upright

from chb.figlib import figure

H = 3.0


@figure("q1-08-ladder-of-answers-2", size=(MOST, H), kind="graph",
        alt="An axis of energy from minus 110 to minus 70 electronvolts. A dashed line across marks the measured value, minus 79.005. Far below it is the answer without the push, minus 108.85. Above it are the average push, minus 74.83, and the best size, minus 77.49.")
def ladder(c):
    page(c, MOST, H)
    f = frame(c, (0, 10), (-112, -70), (1.4, 0.35, 11.9, 6.6))
    upright(c, f, (-110, -100, -90, -80, -70))
    c.path([f(0, SEEN), f(10, SEEN)], color=TOTAL, width=1.2, dash="dashed")
    text(c, *f(0.2, SEEN), f"measured: ${SEEN:.3f}$", INK, "below right", gap=4)
    for x, e, words, pos in ((1.9, NONE, "without the push", "above"), (5.1, FIXED, "average push", "above"), (8.4, SIZE, "best size", "above")):
        level(c, f(x - 1.45, 0)[0], f(x + 1.45, 0)[0], f(0, e)[1])
        text(c, *f(x, e), f"{words}: ${e:.2f}$", INK, pos, gap=4)
