"""I2, Chapter 5, fig:hue-summary. The kinds of bands in one table."""

from _i2_05 import page
from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("a spin must turn", "up to 1", "manganese(II) with water, 0.037", "nearly none"), ("in the d shelves, a centre", "up to 100", "cobalt(II) with six water, 4.8", "pale"),
        ("in the d shelves, no centre", "100 to 1500", "cobalt(II), four neighbours, 470", "strong"), ("from ligand to metal", "1000 and more", "chromate, 4800", "deep"))


@figure("i2-05-summary-band-to-colour", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with four kinds of bands. A spin must turn: strength up to 1, manganese(II) with water 0.037, nearly no colour. Inside the d shelves with a centre: up to 100, cobalt(II) with six water "
            "4.8, pale. Inside the d shelves without a centre: 100 to 1500, cobalt(II) with four neighbours 470, strong. From ligand to metal: 1000 and more, chromate 4800, deep.")
def summary_band_to_colour(c):
    page(c, FULL, 1.95)
    head = [r"\strut " + w for w in ("the electron", "strength", "an example", "the colour")]
    Table(c, [[r"\strut " + w for w in row] for row in ROWS], head=head, height=0.86, widths=[3.9, 2.25, 4.85, 1.9], at=(0.15, 4.75), align="left")
