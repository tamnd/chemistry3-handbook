"""I2, Chapter 5, fig:hue-opening. A cut ruby and a cut emerald."""

from _i2_05 import page
from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i2-05-opening-ruby-and-emerald", size=(FULL, 2.15), aspect="auto", kind="photograph",
        alt="Two photographs. Left: an oval cut ruby, deep red. Right: an emerald with cut corners, bright green.")
def opening_ruby_and_emerald(c):
    page(c, FULL, 2.15)
    for name, middle, high, one, two in (("ruby-cut-red", 3.7, 4.0, "a ruby", "aluminium oxide with a little chromium"),
                                         ("emerald-cut-zambia", 10.0, 4.2, "an emerald", "beryl with a little chromium")):
        p = photo.read("photos/" + name)
        wide = high * p.width / p.height
        photo.show(c, p, wide, at=(middle - wide / 2, 5.35), bar=False, credit=False)
        c.text((middle, 0.75), r"\strut " + one, gap=0)
        c.text((middle, 0.3), r"\strut " + two, gap=0, color="muted")
