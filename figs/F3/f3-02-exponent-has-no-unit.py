"""F3, Chapter 2, fig:usi-exponent-has-no-unit. The exponent E/RT with its units, which leave in pairs."""

from math import exp

from _f3_02 import COUNT, GOOD, LATER, POINT, tint

from chb.figlib import FULL, figure

X = 50 / (8.314 * 298.15)
assert f"{X:.4f} {exp(-X):.2f} {1000 * X:.1f} {exp(-1000 * X):.1e}" == "0.0202 0.98 20.2 1.7e-09"


@figure("f3-02-exponent-has-no-unit", size=(FULL, 1.75), kind="drawing",
        alt="A fraction made of tiles. On top: 50, kilojoule, per mole, and the factor 1000 joules for a kilojoule. Below: 8.314, joule, per "
            "mole, per kelvin, and 298.15 kelvin. The kilojoules, joules, moles and kelvins are struck out in pairs. The result is 20.2 "
            "with no unit.")
def exponent_has_no_unit(c):
    def tile(x, y, w, words, colour, gone=True):
        c.rounded_rect(x, y - 0.45, x + w, y + 0.45, 0.12, color=colour, width=0.9, fill=tint(colour, 0.8))
        c.text((x + w / 2, y), words, pos="center", color=colour)
        if gone:
            c.segment((x + 0.15, y - 0.3), (x + w - 0.15, y + 0.3), color=colour, width=1.1)

    for x, y, w, words, colour, gone in ((0.6, 1, 1.3, "50", "ink", False), (2.0, 1, 1.2, "kJ", POINT, True), (3.3, 1, 1.5, "1/mol", COUNT, True),
                                         (5.8, 1, 1.7, "1000", "ink", False), (7.6, 1, 0.9, "J", GOOD, True), (8.6, 1, 1.5, "1/kJ", POINT, True),
                                         (0.0, -1, 1.7, "8.314", "ink", False), (1.8, -1, 0.9, "J", GOOD, True), (2.8, -1, 1.5, "1/mol", COUNT, True),
                                         (4.4, -1, 1.2, "1/K", LATER, True), (6.6, -1, 1.9, "298.15", "ink", False), (8.6, -1, 0.9, "K", LATER, True)):
        tile(x, y, w, words, colour, gone)
    c.text((5.3, 1), "×", pos="center")
    c.text((6.1, -1), "×", pos="center")
    c.segment((-0.2, 0), (10.4, 0), width=1.0)
    c.text((11.0, 0), "=", pos="center")
    c.rounded_rect(11.6, -0.5, 13.4, 0.5, 0.12, width=1.1, fill="white")
    c.text((12.5, 0), "20.2", pos="center", size="large")
    c.text((13.7, 0), "no unit", pos="right", gap=0, color="muted")
