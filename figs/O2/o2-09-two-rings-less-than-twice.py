"""O2, Chapter 9, fig:bnz-two-rings. The gap of benzene, twice, and the gap of naphthalene (linstrom2026, computed in the text)."""

from _o2_09 import BRICK, FORMED, OUT, bar, error, fused, page, span, sticks, words

from chb.figlib import FULL, figure

H = 2.45
RULER = FORMED["cyclohexene"][0] - FORMED["cyclohexane"][0]
ONE = 3 * RULER - (FORMED["benzene"][0] - FORMED["cyclohexane"][0])
PAIR_OF_RINGS = 5 * RULER - (150 + 182.2)


@figure("o2-09-two-rings-less-than-twice", size=(FULL, H), aspect="auto", kind="graph",
        alt=f"Two bars. The left one is the gap of benzene twice, {2 * ONE:.0f} kJ/mol. The right one is the gap of naphthalene, {PAIR_OF_RINGS:.0f} kJ/mol, with an error of 10. It is lower.")
def two(c):
    page(c, FULL, H)
    zero, u = 0.95, 4.4 / 300
    for v in (0, 100, 200, 300):
        c.path([(1.6, zero + u * v), (12.9, zero + u * v)], color="muted", width=0.5, dash="dotted" if v else "solid")
        words(c, 1.45, zero + u * v, f"${v}$", "muted", "left")
    words(c, 1.45, zero + u * 335, "kJ/mol", "muted")
    a, b = 4.2, 9.4
    bar(c, a, zero, zero + u * ONE, 1.7, BRICK)
    bar(c, a, zero + u * ONE, zero + 2 * u * ONE, 1.7, BRICK, 0.82)
    for k in (0.5, 1.5):
        sticks(c, a, zero + k * u * ONE, 6, (0, 2, 4), bondlength=0.62, width=1.2)
    bar(c, b, zero, zero + u * PAIR_OF_RINGS, 2.4, OUT)
    fused(c, b, zero + 0.5 * u * PAIR_OF_RINGS, ("1-2", "3-4", "4a-8a", "5-6", "7-8"), 0.62, 1.2)
    error(c, b + 1.45, zero + u * PAIR_OF_RINGS, u * 10, width=1.4)
    c.path([(a + 0.85, zero + 2 * u * ONE), (b + 2.2, zero + 2 * u * ONE)], color=BRICK, width=0.9, dash="dashed")
    span(c, b + 2.0, zero + u * PAIR_OF_RINGS, zero + 2 * u * ONE)
    words(c, b + 2.15, zero + u * (PAIR_OF_RINGS + ONE * 2) / 2, f"${2 * ONE - PAIR_OF_RINGS:.0f}$", "#BE123C", "right")
    words(c, a - 1.0, zero + 2 * u * ONE - 0.3, f"${2 * ONE:.0f}$", BRICK, "left")
    words(c, b - 1.35, zero + u * PAIR_OF_RINGS - 0.3, f"${PAIR_OF_RINGS:.0f}$", OUT, "left")
    words(c, a, 0.45, "benzene, twice")
    words(c, b, 0.45, "naphthalene")
