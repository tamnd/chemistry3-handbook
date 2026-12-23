"""S15, Chapter 6, fig:lou-balance-the-boxes. The still of the moving figure balance-the-boxes: hydrogen, oxygen and water in three steps."""

from _s15 import MARK, page
from _s15_06 import cross, eq, group, tick, write

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

STEPS = ((1, 1, 1, "H2 + O2 -> H2O"), (1, 1, 2, "H2 + O2 -> 2 H2O"), (2, 1, 2, "2 H2 + O2 -> 2 H2O"))
WORDS = ("start", r"one more H$_2$O", r"one more H$_2$")


@figure("s15-06-balance-the-boxes", size=(FULL, 2.4), kind="drawing",
        alt="Three steps, each with a left and a right box. Start: one H2 and one O2, and one H2O. O is 2 and 1, so it does not fit. Then one more H2O: O fits, and H is 2 and 4. "
            "Then one more H2: H is 4 and 4, O is 2 and 2, and all fits.")
def f(c):
    page(c, FULL, 2.4)
    for k, ((h, o, w, text), name) in enumerate(zip(STEPS, WORDS, strict=True)):
        x = 0.25 + 4.45 * k
        c.text((x + 2.05, 5.75), f"{k + 1}. {name}", color=MARK)
        ch.box(c, x, 2.35, x + 1.8, 5.4)
        ch.box(c, x + 2.3, 2.35, x + 4.1, 5.4)
        c.arrow((x + 1.85, 3.9), (x + 2.25, 3.9), color=MARK, width=1.2)
        group(c, x + 0.9, 4.55, "H2", h, 0.28, 1, dy=0.75)
        group(c, x + 0.9, 3.0, "O2", o, 0.28)
        group(c, x + 3.2, 3.9, "H2O", w, 0.28, 1, dy=1.3)
        write(c, x + 2.05, 1.85, eq(text, check=k == 2), "")
        for j, (a, left, right) in enumerate((("H", 2 * h, 2 * w), ("O", 2 * o, w))):
            v = 1.2 - 0.55 * j
            c.text((x + 1.75, v), f"{a}: {left} and {right}")
            (tick if left == right else cross)(c, x + 3.2, v, 0.12)
