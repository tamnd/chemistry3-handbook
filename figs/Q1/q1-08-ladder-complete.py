"""Q1, Chapter 8, fig:hli-ladder-complete. Six functions for helium and the measured value."""

from _q1_08 import DIST, FIXED, INK, MANY, NEXT, SEEN, SIZE, SPLIT, THREE, TOTAL, frame, level, page, text, upright

from chb.figlib import figure

H = 3.2
STEPS = ((FIXED, "average push"), (SIZE, "best size"), (SPLIT, "in and out"), (DIST, "the distance"), (THREE, "three terms"), (MANY, "50 terms"))


@figure("q1-08-ladder-complete", size=(NEXT, H), kind="graph",
        alt="Six levels of energy that go down like stairs from left to right, in electronvolts: average push minus 74.83, best size minus 77.49, in and out minus 78.25, the distance minus 78.67, three terms minus 78.98, 50 terms minus 79.014. "
            "The first step is the largest. The last two levels lie on the dashed line of the measured value, minus 79.005.")
def ladder(c):
    page(c, NEXT, H)
    f = frame(c, (0, 12), (-79.6, -74), (1.2, 0.3, 12.7, 7.1))
    upright(c, f, (-79, -78, -77, -76, -75, -74), grid=False)
    c.path([f(0, SEEN), f(12, SEEN)], color=TOTAL, width=1.0, dash="dashed")
    text(c, *f(0.15, SEEN), f"measured: ${SEEN:.3f}$", INK, "below right", gap=4)
    for i, (e, words) in enumerate(STEPS):
        x = 1.1 + 1.96 * i
        level(c, f(x - 0.85, 0)[0], f(x + 0.85, 0)[0], f(0, e)[1])
        text(c, *f(x, e), f"${e:.3f}$" if e == MANY else f"${e:.2f}$", INK, "above", gap=4)
        text(c, f(x, e)[0], f(x, e)[1] + 0.72, words, INK)
