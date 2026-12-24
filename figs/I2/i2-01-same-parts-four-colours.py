"""I2, Chapter 1, fig:wer-same-parts. The parts of the four salts, counted out for one cobalt atom."""

from _i2_01 import FOUR, ball, metal, page, panel, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-same-parts-four-colours", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Four boxes, one for each salt. Each has one cobalt and three chlorine. The box of the yellow salt has six ammonia, the rose one "
            "five ammonia and one water, the purple one five ammonia, and the green one four ammonia.")
def same_parts_four_colours(c):
    page(c, FULL, 2.5)
    for k, (_, word, colour, n, water, *_) in enumerate(FOUR):
        x = 0.1 + 3.33 * k
        panel(c, x, 0.1, x + 3.17, 6.25)
        c.polygon([(x + 0.04, 5.5), (x + 3.13, 5.5), (x + 3.13, 6.15), (x + 0.04, 6.15)], fill=tint(colour, 0.35), color=None, width=0)
        c.text((x + 1.58, 5.82), rf"\strut {word}", gap=0)
        metal(c, (x + 1.58, 4.95), "Co", 0.34)
        for i in range(3):
            ball(c, (x + 0.73 + 0.85 * i, 4.0), "Cl", "#15803D", 0.34)
        for i in range(n):
            ball(c, (x + 0.73 + 0.85 * (i % 3), 2.95 - 0.85 * (i // 3)), "NH3", "#2563EB", 0.36)
        if water:
            ball(c, (x + 0.73 + 0.85 * 2, 2.1), "H2O", "#C2410C", 0.36)
        c.text((x + 1.58, 1.05), rf"\strut 3 Cl, {n} NH$_3$", gap=0)
        c.text((x + 1.58, 0.55), r"\strut and one water" if water else r"\strut", gap=0, color="#C2410C" if water else "ink")
