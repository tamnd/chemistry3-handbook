"""A3, Chapter 10: check what mass tells."""

from _a3_10 import page, table
from chb.figlib import FULL, figure


@figure("a3-10-check-what-mass-tells", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table with four lines and an empty last column. The lines are: a line at 195 from rods; a hill at 195.0877 plus or "
            "minus 0.0004 by itself; the same hill with the time of pure caffeine; a hill at 195.0877 that is twice as wide as the "
            "others.")
def check_what_mass_tells(c):
    page(c, FULL, 2.3)
    table(c, 0.25, 5.55, [0.7, 7.9, 4.35], [["", "what you see", "what you know"], ["1", "a line at 195, from rods", ""], ["2", "a hill at $195.0877 \\pm 0.0004$, nothing else", ""],
          ["3", "the same hill, at the time of pure caffeine", ""], ["4", "a hill at 195.0877, twice as wide as all others", ""]], row=0.98)
