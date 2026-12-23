"""I2, Chapter 1, fig:wer-page. The head and the first table of page 43 of the paper of Werner and Miolati, 1893."""

from _i2_01 import value

from chb.figlib import WIDE, figure, photo

COLOURS = "real"


@figure("i2-01-one-page-of-1893", size=(WIDE, 1.75), aspect="equal", kind="photograph",
        alt="A piece of a printed page in German, number 43. Under the formula of bromopurpureo cobalt bromide, with Co, (NH3)5 and Br in "
            "square brackets and Br2 outside, stands a table with four rows: 250 litres, 229.8 and 231.1, mean 230.5; 500, twice 244.7; 1000, "
            "twice 257.6; 2000, 266.5 and 269.7, mean 268.1.")
def one_page_of_1893(c):
    assert [value("Bromopurpureokobaltbromid", v) for v in (250, 500, 1000, 2000)] == [230.5, 244.7, 257.6, 268.1]
    photo.show(c, photo.read("photos/werner-miolati-1893-p43"), 11.4, bar=False, credit=False)
