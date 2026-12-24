"""P7, Chapter 14, fig:abs-wrong-more-true. A true zero that does not exist, and one couple with two distances."""

from _p7 import CATION, STRUT, page
from _p7_14 import ABS, COUPLES, level, rung, say

from chb.figlib import FULL, figure

ZN = level(COUPLES["Zn"])
assert round(ZN, 2) == -3.68 and round(ZN + ABS, 2) == 0.76


@figure("p7-14-wrong-more-true", size=(FULL, 2.8), kind="drawing",
        alt="Left, crossed out: a ruler with a foot called true zero and hydrogen 4.44 volts above it, called the real value. Right: the level of zinc between two others. It is 3.68 volts from an electron at rest outside and 0.76 volts from hydrogen.")
def ruler(c):
    page(c, FULL, 2.8)
    c.text((3.0, 6.65), STRUT + r"\textbf{wrong}")
    c.text((9.6, 6.65), STRUT + r"\textbf{two distances}")
    c.arrow((1.6, 1.0), (1.6, 6.0), width=1.1)
    for k in range(6):
        c.segment((1.45, 1.0 + 0.85 * k), (1.6, 1.0 + 0.85 * k), width=0.7)
    rung(c, 1.0, 5.0, 1.0)
    say(c, (3.0, 0.6), "the true zero", pos="center")
    rung(c, 1.6, 5.0, 1.0 + 0.85 * ABS)
    say(c, (3.3, 1.0 + 0.85 * ABS + 0.32), "hydrogen: 4.44 V", pos="center")
    c.segment((2.0, 1.3), (4.6, 4.45), color=CATION, width=1.6)
    c.segment((2.0, 4.45), (4.6, 1.3), color=CATION, width=1.6)

    def y(e):
        return 5.6 + 1.02 * e

    rung(c, 7.4, 10.4, y(0), dash="dashed")
    say(c, (10.5, y(0)), "at rest outside")
    rung(c, 7.4, 10.4, y(ZN), color="accent")
    say(c, (10.5, y(ZN)), "zinc", color="accent")
    rung(c, 7.4, 10.4, y(-ABS))
    say(c, (10.5, y(-ABS)), "hydrogen")
    c.arrow((8.4, y(ZN)), (8.4, y(0)), both=True, width=1.1)
    say(c, (8.4, y(ZN / 2)), "3.68 V", gap=4)
    c.arrow((9.2, y(ZN)), (9.2, y(-ABS)), both=True, width=1.1)
    say(c, (9.2, y((ZN - ABS) / 2)), "0.76 V", gap=4)
