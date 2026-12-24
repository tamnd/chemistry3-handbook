"""F7, Chapter 9, fig:see-summary. From the zero integral to two lights, the centre and the conclusions."""

from _f7 import INVERSION, page
from _f7_08 import square, tint
from _f7_09 import INFRARED, RAMAN

from chb.figlib import FULL, figure


def plate(c, p, q, lines, color="ink", fill="white", size="small"):
    square(c, p, q, color=color, fill=fill, width=1.2)
    n = len(lines)
    for k, words in enumerate(lines):
        c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.48 * ((n - 1) / 2 - k)), words, size=size)


@figure("f7-09-summary-zero-unless", size=(FULL, 3.6), kind="drawing",
        alt="A plan in four steps. At the top the sentence: the integral is zero unless the product contains the row that no move changes. From it two arrows go to infrared light, with the rows of x, y and z, and to Raman light, with the rows of the squares and products. Between them stands: with a centre infrared is u and Raman is g, and nothing is in both. The lines from the two kinds of light join in one line. From it two arrows go down to two answers, which hold for both kinds of light: a band is there, and this refutes each shape that forbids it, if no leak explains it. A band is missing, and this refutes nothing by itself.")
def plan(c):
    page(c, FULL, 3.6)
    plate(c, (1.9, 7.65), (11.56, 8.95), ("The integral is zero unless the product under it", "contains the row that no move changes."), fill=tint("#CBD5E1", 0.6))
    for s, color, lines in ((-1, INFRARED, ("infrared light", "row of x, y or z")), (1, RAMAN, ("Raman light", "row of a square", "or a product"))):
        x = 6.73 + 4.6 * s
        c.arrow((6.73 + 2.6 * s, 7.6), (x, 6.55), color="ink", width=1.6)
        plate(c, (x - 1.95, 4.85), (x + 1.95, 6.5), lines, color=color, fill=tint(color, 0.88))
        c.segment((x, 4.8), (x, 4.15), color="ink", width=1.6)
        c.arrow((6.73 + 3.4 * s, 4.15), (6.73 + 3.4 * s, 3.45), color="ink", width=1.6)
    c.segment((2.13, 4.15), (11.33, 4.15), color="ink", width=1.6)                          # both answers belong to both lights
    plate(c, (4.75, 4.6), (8.71, 6.75), ("with a centre:", "infrared u, Raman g,", "nothing in both"), color=INVERSION, fill=tint(INVERSION, 0.9))
    plate(c, (0.3, 1.2), (6.35, 3.4), ("a band is there", "refutes each shape that forbids it,", "if no leak explains it"), color="ink")
    plate(c, (7.1, 1.2), (13.16, 3.4), ("a band is missing", "refutes nothing by itself:", "allowed may be weak"), color="ink")
    c.text((3.3, 0.65), "a hard answer")
    c.text((10.13, 0.65), "a soft answer")
