"""I2, Chapter 6, fig:spn-summary. From the gap to the moment in four steps."""

from _i2_06 import AIMS, BETWEEN, METAL, page, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-choice-of-spin", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A chart. Count the d electrons. With 1 to 3 or 8 to 10 there is one filling. With 4 to 7 in an octahedron compare the gap with the price of a pair: a gap smaller than the price gives high spin, a wider one low spin. Then count the "
            "single electrons and compute the moment.")
def choice_of_spin(c):
    page(c, FULL, 2.7)

    def box(x0, y0, x1, y1, one, two="", hue=METAL):
        c.rounded_rect(x0, y0, x1, y1, 0.12, color=hue, width=1.3, fill=tint(hue, 0.92))
        mid = (y0 + y1) / 2
        say(c, (x0 + x1) / 2, mid + (0.27 if two else 0), one, bold=True)
        if two:
            say(c, (x0 + x1) / 2, mid - 0.27, two, small=True)
    box(0.2, 4.9, 3.6, 6.3, "count the d electrons", "of the metal ion")
    box(5.0, 4.9, 9.0, 6.3, "4 to 7, six neighbours", "compare gap and price")
    box(5.0, 2.7, 8.6, 4.0, "high spin", "gap smaller than the price", AIMS)
    box(9.6, 2.7, 13.2, 4.0, "low spin", "gap wider than the price", BETWEEN)
    box(0.2, 2.7, 3.6, 4.0, "one filling only", "1 to 3 and 8 to 10")
    box(2.6, 0.2, 10.8, 1.5, "count the single electrons $n$", r"moment near $\sqrt{n(n+2)}$, more if the orbit helps")
    for a, b in (((3.65, 5.6), (4.95, 5.6)), ((1.9, 4.85), (1.9, 4.05)), ((6.8, 4.85), (6.8, 4.05)), ((9.05, 5.4), (11.0, 4.05)), ((1.9, 2.65), (3.4, 1.55)), ((6.8, 2.65), (6.8, 1.55)), ((11.4, 2.65), (10.0, 1.55))):
        c.arrow(a, b, color="muted", width=1.3)
