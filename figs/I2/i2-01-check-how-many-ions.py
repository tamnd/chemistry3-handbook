"""I2, Chapter 1, fig:wer-check-ions. Three salts without a name on the axis of the needle."""

from _i2_01 import bands, needle_axis, page, value

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-check-how-many-ions", size=(FULL, 1.2), aspect="auto", kind="graph",
        alt="The axis of the molar conductivity with the grey fields of the groups, without the number of ions. Q stands at 106.8, R at 236.8 "
            "and P at 399.5.")
def check_how_many_ions(c):
    page(c, FULL, 1.2)
    at = needle_axis(c, 0.5, 13.0, 1.15, hi=560)
    bands(c, at, 1.16, 2.6, words=False)
    for name, v in (("P", value("Tetraminroseokobaltbromid")), ("Q", value("Erstes Salz von Cossa")), ("R", value("Xanthokobaltbromid"))):
        c.circle((at(v), 1.6), 0.11, fill="#BE123C", color="#BE123C", width=0.6)
        c.text((at(v), 2.15), rf"\textbf{{{name}}}", gap=0)
