"""T3, Chapter 6, fig:nrj-three-grids. Five kilowatt hours on three grids."""

from _t3 import page, words
from _t3_06 import GRIDS, axis, bar
from chb.figlib import FULL, figure


@figure("t3-06-three-grids", size=(FULL, 2.4), kind="drawing",
        alt="Three lying bars for the same five kilowatt hours. Upstate New York 0.55 kilograms, the United Kingdom 0.89, Puerto "
            "Rico 3.5.")
def views(c):
    page(c, FULL, 2.4)
    for (name, k), y, t in zip(GRIDS, (4.9, 3.75, 2.6), ("0.55", "0.89", "3.5"), strict=True):
        words(c, 3.6, y, name, pos="left")
        x = bar(c, 3.8, y, 5 * k, 0.44, 0.65, "grey")
        words(c, x + 0.12, y, t, pos="right")
    axis(c, 3.8, 12.95, 1.85, [(3.8 + v / 0.44, str(v)) for v in range(5)])
    words(c, 8.4, 0.85, "kg of carbon dioxide for 5 kWh, year 2023")
