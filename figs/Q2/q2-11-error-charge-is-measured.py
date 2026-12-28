"""Q2, Chapter 11, fig:chg-not-measured. A number from an instrument, and a number from a rule."""

from _q2_11 import (BACK, FIELD, FULL, GREY, HYBRID, RULE_NAME, WARN, arrow, card, cos, finer, np, oxygen, page, plane, radians, rect,
                    sin, spots, tint, true_minus, words)

from chb.figlib import figure


@figure("q2-11-error-charge-is-measured", size=(FULL, 2.1), kind="drawing",
        alt="Two rows. Top: gas between two plates, an arrow, a dial, and the result 1.67 debye. Bottom: a cloud with two nuclei, an arrow to a card with the words a rule cuts, "
            "and a card with three different charges, one for each of three rules.")
def fig(c):
    page(c, FULL, 2.1)
    words(c, 0.1, 5.05, "a measured number", pos="right", gap=0)
    for y in (3.35, 4.45):
        c.segment((0.6, y), (3.6, y), width=2.4)
    for x, y, a in ((1.0, 3.8, 70), (1.7, 4.05, 100), (2.4, 3.75, 85), (3.1, 4.0, 60)):
        u = (0.24 * cos(radians(a)), 0.24 * sin(radians(a)))
        arrow(c, (x - u[0], y - u[1]), (x + u[0], y + u[1]), color=HYBRID, width=1.1)
    arrow(c, (4.0, 3.9), (5.2, 3.9), width=1.2)
    c.circle((6.8, 3.9), 0.95, width=1.3, fill=tint(GREY, 0.93))
    for a in range(-120, 121, 30):
        t = radians(90 - a)
        c.segment((6.8 + 0.76 * cos(t), 3.9 + 0.76 * sin(t)), (6.8 + 0.9 * cos(t), 3.9 + 0.9 * sin(t)), width=0.8)
    c.segment((6.8, 3.9), (7.25, 4.4), color=WARN, width=1.5)
    arrow(c, (8.2, 3.9), (9.4, 3.9), width=1.2)
    card(c, 9.7, 3.35, 13.3, 4.45, "1.67 D", color=HYBRID)
    words(c, 0.1, 2.35, "a charge", pos="right", gap=0)
    x, y, g = plane()
    x, y, g = finer(x, y, np.log2(g))
    for n, k in ((-9, 0.9), (-6, 0.75), (-3, 0.55), (-1, 0.35)):
        spots(c, x, y, g - n, tint(HYBRID, k), (1.7, 1.15), 0.36, layer=BACK)
    arrow(c, (4.0, 1.1), (5.2, 1.1), width=1.2)
    card(c, 5.4, 0.45, 8.2, 1.75, ["a rule", "cuts"], color=FIELD)
    arrow(c, (8.4, 1.1), (9.4, 1.1), width=1.2)
    rect(c, 9.7, 0.1, 13.3, 2.1, color=FIELD, fill=FIELD, k=0.92, width=0.9)
    for i, r in enumerate(("Mulliken", "Hirshfeld", "field")):
        words(c, 9.9, 1.7 - 0.6 * i, RULE_NAME[r], pos="right", gap=0)
        words(c, 13.1, 1.7 - 0.6 * i, true_minus(oxygen("methanol", r)), pos="left", gap=0)
