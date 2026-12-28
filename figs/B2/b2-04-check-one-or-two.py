"""B2, Chapter 4, fig:nad-check-one-or-two. A table with five carriers and empty boxes."""

from _b2_04 import GREY, page, say
from chb.figlib import FULL, figure

H = 2.5


@figure("b2-04-check-one-or-two", size=(FULL, H), kind="drawing",
        alt="A table with three columns: the carrier, electrons at one time, and where it is. The rows are NADH, flavin, ubiquinone, iron-sulfur "
            "cluster and cytochrome c. The boxes of the other two columns are empty.")
def draw(c):
    page(c, FULL, H)
    say(c, 2.2, 5.95, "carrier", color="mutedtext")
    say(c, 7.1, 5.95, "electrons at one time", color="mutedtext")
    say(c, 11.2, 5.95, "where it is", color="mutedtext")
    for k, name in enumerate(("NADH", "flavin", "ubiquinone", r"iron-sulfur cluster", "cytochrome c")):
        y = 5.05 - 1.0 * k
        say(c, 0.5, y, name, "right")
        for a, b in ((5.6, 8.6), (9.3, 13.1)):
            c.rounded_rect(a, y - 0.36, b, y + 0.36, 0.08, color=GREY, width=0.9, fill="white")
        c.segment((0.3, y - 0.5), (13.2, y - 0.5), color="light", width=0.5)
