"""I2, Chapter 1, fig:wer-names. The four salts with colour, old name and the formula of 1890."""

from _i2_01 import FOUR, crystals, f, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

COLOURS = "real"


@figure("i2-01-names-by-colour", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four rows. Yellow, luteo, cobalt chloride with six ammonia. Rose, roseo, with five ammonia and one water. Purple, "
            "purpureo, with five ammonia. Green, praseo, with four ammonia. Beside each colour is a small heap of drawn crystals.")
def names_by_colour(c):
    page(c, FULL, 1.75)
    rows = [["", rf"\strut {word}", rf"\strut \textit{{{name}}}", f(old)] for name, word, _, _, _, old, _, _ in FOUR]
    t = tb.Table(c, rows, head=["", "colour", "old name", "formula of 1890"], widths=[2.2, 2.6, 3.2, 4.6], height=0.78, at=(0.4, 4.2),
                 align=["center", "left", "left", "left"])
    for k, (_, _, colour, *_) in enumerate(FOUR):
        x, y = t.center(k, 0)
        crystals(c, x - 0.6, x + 0.6, y - 0.26, 5, colour, seed=k + 11, s=0.24)
