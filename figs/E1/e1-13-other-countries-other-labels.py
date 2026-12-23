"""E1, Chapter 13, fig:cla-other-countries. Four questions, with the answers of the European Union and of the United States."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT
from _e1_label import STRUT

from chb.figlib import FULL, figure, table

ROWS = (("free order in a cosmetic", r"under 1\,\%", r"under 1\,\%"),
        ("signs on a cleaner", "nine red signs", "words are asked for"),
        ("signal words", "Danger, Warning", "+ Caution"),
        ("time on a cosmetic", "date or open jar", "no law asks for it"))


@figure("e1-13-other-countries-other-labels", size=(FULL, 1.75), kind="graph",
        alt="A table with four rows and the columns European Union, United States and your country. Free order in a cosmetic: under 1 percent in both. Signs on a "
            "cleaner: nine red signs, and words. Signal words: Danger and Warning, and in the United States Caution as well. Time on a cosmetic: a date or the "
            "open jar, and no law asks for it. The column for your country is empty.")
def rows(c):
    page(c, FULL, 1.75)
    t = table.Table(c, [[STRUT + r[1], STRUT + r[2], STRUT] for r in ROWS], head=[STRUT + x for x in ("European Union", "United States", "your country")],
                    left=[STRUT + r[0] for r in ROWS], widths=(3.05, 3.5, 2.3), height=0.66, at=(4.4, 3.95), align="left", pad=0.14)
    for k, colour in enumerate((CAN, BACK_SIDE, FRONT)):
        t.tint(col=k, color=colour)
