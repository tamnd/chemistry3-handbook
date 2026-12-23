"""O1, Chapter 6, fig:mir-lab-line. The angles that the page foretells for four depths, for yellow light and for the green of a screen."""

from _o1_06 import SUGAR, grey, page, tint, words

from chb.figlib import FULL, figure, physics

COLOURS = "real"
W = 0.95 * FULL
RHO = 0.50                                               # g/mL
DEPTHS = (2.5, 5.0, 7.5, 10.0)                           # cm
L1, R1, L2, R2 = 546.23, 20.38 / 0.26016, 589.44, 17.306 / 0.26016        # nm and specific rotation, the standard sugar of NIST
Q = (R1 * L1 ** 2 - R2 * L2 ** 2) / (R1 - R2)


def turn(nm, depth):
    """The angle for a wavelength, with the curve of fig:mir-colour through the green and the yellow value."""
    return R1 * (L1 ** 2 - Q) / (nm ** 2 - Q) * depth / 10 * RHO


@figure("o1-06-lab-line", size=(W, 2.7), aspect="auto", kind="graph",
        alt="A graph of the angle against the depth from 0 to 11 cm. A green band through zero reaches 39 to 42 degrees at 10 cm, with bars at 2.5, 5, "
            "7.5 and 10 cm of 3 degrees to each side. A thin yellow line reaches 33 degrees at 10 cm.")
def lab_line(c):
    page(c, W, 2.7)
    f = physics.Frame(c, (0, 11), (0, 50), box=(1.3, 1.15, 9.3, 6.2))
    f.axes("", "", "", "", xticks=(0, 2.5, 5, 7.5, 10), yticks=(0, 10, 20, 30, 40, 50))
    lo, hi = turn(550, 11), turn(530, 11)
    assert 38.4 < turn(550, 10) < 39.5 and 41 < turn(530, 10) < 42.5 and abs(turn(589.44, 10) - SUGAR * RHO) < 0.05
    c.path([tuple(f(0, 0)), tuple(f(11, lo)), tuple(f(11, hi))], closed=True, fill=tint("#2E9E3F", 0.55), color=None)
    c.segment(tuple(f(0, 0)), tuple(f(11, turn(589.44, 11))), color="#B98900", width=1.4)
    for d in DEPTHS:
        m = (turn(530, d) + turn(550, d)) / 2
        a, b = f(d, m - 3), f(d, m + 3)
        c.segment(tuple(a), tuple(b), color="ink", width=1.2)
        for p in (a, b):
            c.segment((p[0] - 0.12, p[1]), (p[0] + 0.12, p[1]), color="ink", width=1.2)
        c.circle(tuple(f(d, m)), 0.08, n=24, fill="ink", color=None)
    words(c, 9.5, f(11, hi)[1] - 0.12, "green, 530 to 550 nm", "#1F7A2E", pos="right")
    words(c, 9.5, f(11, turn(589.44, 11))[1], "yellow, 589 nm", "#8A6500", pos="right")
    grey(c, 9.5, 2.2, "bars: 3° to each side", pos="right")
    words(c, 5.3, 0.35, "depth of the solution in cm")
    c.text((0.15, 6.55), r"\strut angle in degrees", pos="right", gap=0)
