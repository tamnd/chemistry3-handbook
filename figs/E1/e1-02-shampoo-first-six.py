"""E1, Chapter 2, fig:hai-six. The first six lines on an invented bottle of shampoo, and the job of each."""

from _e1 import FAT, METAL, MINUS, PLAIN, WATER, page
from _e1_02 import STRUT
from _e1_label import pack

from chb.figlib import FULL, figure

LINES = (("Aqua", "water, which carries all the rest", WATER), ("Sodium Laureth Sulfate", "washes: a minus on its head", MINUS), ("Cocamidopropyl Betaine", "helps it: a plus and a minus", PLAIN),
         ("Sodium Chloride", "table salt: makes it thick", METAL), ("Sodium Benzoate", "keeps microbes from growing", "#4B5563"), ("Parfum", "a smell, which washes nothing", FAT))


@figure("e1-02-shampoo-first-six", size=(FULL, 1.95), kind="drawing",
        alt="An invented bottle of shampoo with six ingredients. Beside them their jobs: water carries the rest, laureth sulfate washes, a betaine helps it, "
            "table salt makes it thick, sodium benzoate keeps microbes from growing, and perfume smells.")
def first_six(c):
    page(c, FULL, 1.95)
    ys = pack(c, 0.3, 0.2, 5.6, 4.4, "Shampoo", [a for a, _, _ in LINES], kind="bottle", colour=PLAIN)
    for (_, job, colour), (_left, (x, y)) in zip(LINES, ys, strict=True):
        c.segment((x + 0.15, y), (6.4, y), color="muted", width=0.6)
        c.circle((6.55, y), 0.1, color=None, fill=colour)
        c.text((6.85, y), STRUT + job, pos="right", gap=0)
