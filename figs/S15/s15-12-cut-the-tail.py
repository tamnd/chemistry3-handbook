"""S15, Chapter 12, fig:sig-cut-the-tail. The still of the moving figure cut-the-tail, for ten digits, three and two."""

from _s15 import STRUT, page
from _s15_12 import SAID, SEEN, band, gas, line

from chb.figlib import FULL, figure

LOW, HIGH = gas(4.95), gas(5.05)
ROWS = (("2.619331032 g", 9), ("2.62 g", 2), ("2.6 g", 1))
assert (f"{LOW:.2f}", f"{HIGH:.2f}") == ("2.59", "2.65")


@figure("s15-12-cut-the-tail", size=(FULL, 1.95), kind="graph",
        alt=("Three rows over one line from 2.50 g to 2.70 g. In each row an orange bar from 2.59 to 2.65 shows what the scale allows. For "
             "the number 2.619331032 the blue bar is a thin line, for 2.62 it is short, and for 2.6 it goes from 2.55 to 2.65 and holds the "
             "orange bar."))
def draw(c):
    page(c, FULL, 1.95)
    x = line(c, 3.9, 12.3, 0.75, 2.50, 2.70, (2.50, 2.55, 2.60, 2.65, 2.70))
    for k, (words, digits) in enumerate(ROWS):
        y, value = 4.2 - 1.2 * k, round(gas(5.0), digits)
        half = 0.5 * 10.0 ** -digits
        c.text((1.8, y), STRUT + words)
        band(c, x(LOW), x(HIGH), y + 0.21, SAID, 0.3)
        band(c, x(value - half), x(value + half), y - 0.21, SEEN, 0.3)
        c.segment((0.3, y - 0.6), (12.9, y - 0.6), color="muted", width=0.4)
    c.text((x(HIGH) + 0.1, 4.41), STRUT + "what the scale allows", pos="right")
    c.text((x(2.62) + 0.2, 3.99), STRUT + "what the number claims", pos="right")
