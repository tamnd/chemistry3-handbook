"""E1, Chapter 11, fig:led-cold-phone. How well the liquid of a cell carries ions, warm and cold: 10 and 3 mS/cm (tan2021)."""

from _e1 import METAL, page
from _e1_11 import LIQUID, box, lithium, phone, words

from chb.figlib import FULL, figure, tint

ROWS = (("in a warm room", 10, True), ("at $-20\\ ^\\circ\\mathrm{C}$", 3, False))
assert ROWS[1][1] / ROWS[0][1] == 0.3


@figure("e1-11-cold-phone", size=(FULL, 1.95), kind="graph",
        alt="Two rows. In a warm room a long bar of ten parts and a phone that shines. At minus 20 degrees Celsius a bar of three parts and a dark phone.")
def cold_phone(c):
    page(c, FULL, 1.95)
    words(c, 6.6, 4.6, "how well the liquid carries ions")
    for k, (name, parts, on) in enumerate(ROWS):
        y = 2.45 - 1.95 * k
        words(c, 0.1, y + 0.7, name, pos="right")
        for i in range(10):
            box(c, 3.6 + 0.6 * i, y + 0.35, 4.2 + 0.6 * i, y + 1.05, fill=tint(METAL, 0.55) if i < parts else LIQUID, color="muted" if i >= parts else METAL, width=0.5)
        lithium(c, (3.6 + 0.6 * parts - 0.3, y + 0.7), 0.17)
        phone(c, 10.9, y + 0.75, 1.65, on=on)
        words(c, 11.55, y + 0.75, "stays on" if on else ["switches", "itself off"], pos="right")
