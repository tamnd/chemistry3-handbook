"""O1, Chapter 6, fig:mir-depth. The angle of three solutions of table sugar against the length of the tube, from the law."""

from _o1_06 import IN, LIGHT, ONE, SUGAR, page, words

from chb.figlib import FULL, figure, physics

W = 0.9 * FULL


@figure("o1-06-angle-against-depth", size=(W, 2.6), aspect="auto", kind="graph",
        alt="Three straight lines from zero: angle in degrees against the length of the tube from 0 to 20 cm. With 0.50 g in each mL the line "
            "reaches 66.5 degrees at 20 cm, with 0.25 g half as much, and with 0.10 g 13.3 degrees.")
def lines(c):
    page(c, W, 2.6)
    f = physics.Frame(c, (0, 20), (0, 70), box=(1.3, 1.15, 8.6, 6.05))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 10, 20, 30, 40, 50, 60, 70))
    for rho, col, dash, text in ((0.50, LIGHT, "solid", "0.50 g/mL"), (0.25, ONE, "dashed", "0.25 g/mL"), (0.10, IN, "dotted", "0.10 g/mL")):
        end = SUGAR * 2.0 * rho
        c.segment(tuple(f(0, 0)), tuple(f(20, end)), color=col, width=1.8, dash=dash)
        for length in (5, 10):
            c.circle(tuple(f(length, SUGAR * length / 10 * rho)), 0.07, n=24, fill=col, color=None)
        c.text(tuple(f(20, end) + (0.3, 0)), r"\strut " + text, color=col, pos="right", gap=0)
    assert SUGAR * 1.0 * 0.50 == 33.25
    words(c, 4.95, 0.35, "length of the tube in cm")
    c.text((0.15, 6.6), r"\strut angle in degrees", pos="right", gap=0)
