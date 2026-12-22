"""F3, Chapter 5, fig:bud-known-value-inside. Four results of the chapter against the table."""

from _f3_05 import (AFTER, DENSITY, DISPLAY, FACTOR, LATER, MEAN, RATIO_LINE, READ, SALT, SALT_SHOWN, SALT_TRUE, TOTAL, VOLUME, WATER, across,
                    held, total)

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALONE = SALT_SHOWN / VOLUME * DENSITY / (DISPLAY / VOLUME)
ROWS = (("water", DENSITY, TOTAL, WATER[20], READ), ("water, after the coins", DENSITY / FACTOR, total(AFTER.values()), WATER[20], READ),
        ("salt water", ALONE, TOTAL, SALT_TRUE, MEAN), ("salt water against water", SALT, RATIO_LINE, SALT_TRUE, MEAN))
assert f"{ALONE:.3f}" == "1.051"


@figure("f3-05-known-value-inside", size=(FULL * 0.9, 2.2), aspect="auto", kind="graph",
        alt="Four rows on an axis of density from 0.96 to 1.08 grams in a millilitre. Water 1.015 with 0.027 on each side, water after the coins "
            "1.001 with 0.024, both around the table value 0.998. Salt water by itself 1.051 with 0.028, and against water 1.034 with 0.006, both "
            "with the table value 1.034 inside.")
def known_value_inside(c):
    f = ph.Frame(c, (0.893, 1.085), (-0.3, 5.2))
    for i, (name, v, percent, known, colour) in enumerate(ROWS):
        y = 4.7 - 1.05 * i
        u = v * percent / 100
        assert abs(v - known) < u, name
        c.text(f(0.965, y), name, pos="left", gap=0)
        c.segment(f(known, y - 0.42), f(known, y + 0.42), color=LATER, width=1.3, dash="dashed")
        held(c, f, v, u, y, colour, cap=0.13)
    across(c, f, 0.97, 1.085, (0.98, 1.00, 1.02, 1.04, 1.06, 1.08), "{:.2f}", "density, in g/mL", y=0.8, dy=0.1, down=0.42, below=1.0)
