"""F3, Chapter 2, fig:usi-glucose-two-countries. Glucose in blood with a ruler in mg/dL and one in mmol/L."""

from _f3_02 import GOOD, POINT, tint

from chb.figlib import FULL, figure

M = 180.156                                              # g/mol, C6H12O6
U = 17.0 / 200                                           # drawing units for 1 mg/dL
assert f"{100 / M * 10:.2f} {5.6 * M / 10:.0f} {M / 10:.1f}" == "5.55 101 18.0"


@figure("f3-02-glucose-two-countries", size=(FULL, 1.9), kind="graph",
        alt="A bar with two rulers. The upper ruler goes from 0 to 200 milligrams in a decilitre, the lower one from 0 to 11 millimoles in a "
            "litre. A line cuts both at one place. At its upper end a display says 100, at its lower end a display says 5.6.")
def glucose_two_countries(c):
    x = 100 * U
    c.polygon([(0, 0), (17, 0), (17, 0.55), (0, 0.55)], color=None, fill=tint(GOOD, 0.8))
    for y, s, step, stop, k, unit, colour in ((0.55, 1, 20, 200, U, "mg/dL", POINT), (0, -1, 1, 11, U * M / 10, "mmol/L", GOOD)):
        c.segment((0, y), (17.0, y), color=colour, width=0.9)
        for v in range(0, stop + 1, step):
            c.segment((v * k, y), (v * k, y + 0.2 * s), color=colour, width=0.8)
            if v != 100:
                c.text((v * k, y + 0.55 * s), str(v), pos="center", size="footnotesize")
        c.text((17.4, y + 0.1 * s), unit, pos="right", gap=0, color=colour)
    c.segment((x, -1.0), (x, 1.2), width=1.1)
    for y, words, colour in ((1.75, "100", POINT), (-1.55, "5.6", GOOD)):
        c.rounded_rect(x - 1.1, y - 0.55, x + 1.1, y + 0.55, 0.15, color=colour, width=1.0, fill="white")
        c.text((x, y), words, pos="center", color=colour, size="large")
