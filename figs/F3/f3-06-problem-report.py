"""F3, Chapter 6, fig:prp-problem-report. A page with three faults, for the problem exr:prp-find-three-faults. Made up."""

from math import hypot, sqrt

from _f3_06 import MEAN

from chb.figlib import FULL, figure

GRAMS = hypot(0.13, 0.10)
MASS = 100 * GRAMS / 30
assert f"{hypot(0.1, 0.1):.2f} {sqrt(3) * 0.5:.2f} {hypot(0.1, 0.1) + sqrt(3) * 0.5:.1f}" == "0.14 0.87 1.0"
assert f"{GRAMS:.2f} {MASS:.2f} {hypot(MASS, 1.5):.1f} {2.5 * hypot(MASS, 1.5) / 100:.2f} {2.5 * 0.01:.3f}" == "0.16 0.55 1.6 0.04 0.025"
P = r"\%"
LINES = (("block in its cup: 130.0 g, empty cup: 100.0 g; each good to 0.1" + P + ", separate causes", False),
         ("sides: 2.00, 2.00 and 3.00 cm; one calliper, and its factor is good to 0.5" + P, False),
         ("1. mass = 30.0 g, good to $\\sqrt{0.1^2 + 0.1^2}$ = 0.14" + P, True),
         ("2. volume = 12.0 cm³, good to $\\sqrt{0.5^2 + 0.5^2 + 0.5^2}$ = 0.87" + P, True),
         ("3. density = 2.50 g/cm³, good to 0.14" + P + " + 0.87" + P + " = 1.0" + P, True),
         ("Result: 2.50 ± 0.025 g/cm³", True))


@figure("f3-06-problem-report", size=(FULL * 0.9, 2.2), kind="drawing",
        alt="A page with the title Density of a block of glass. Block in its cup 130.0 g and empty cup 100.0 g, each good to 0.1 percent, separate causes. Three "
            "sides with one calliper whose factor is good to 0.5 percent: 2.00, 2.00 and 3.00 cm. Step 1: mass 30.0 g, good to 0.14 percent. Step 2: volume "
            "12.0 cubic centimetres, good to 0.87 percent. Step 3: density 2.50, good to 0.14 plus 0.87, that is 1.0 percent. Result 2.50 plus or minus 0.025.")
def problem_report(c):
    c.polygon([(0, 0), (34, 0), (34, 10.6), (0, 10.6)], width=1.0, fill="white")
    c.text((0.7, 9.8), "The density of a block of glass", pos="right", gap=0)
    c.segment((0.7, 9.1), (33.3, 9.1), width=0.8)
    for i, (line, strong) in enumerate(LINES):
        y = 8.3 - 1.4 * i - (0.3 if i > 1 else 0)
        c.text((0.7, y), line, pos="right", gap=0, size="footnotesize" if not strong else None, color=MEAN if i == 5 else "ink")
    c.segment((0.7, 6.1), (33.3, 6.1), color="light", width=0.6)
