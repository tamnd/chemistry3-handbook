"""S15, Chapter 6, fig:lou-check-read-aloud. Four readers for the equation of carbon monoxide."""

from _s15 import GREY, MARK, STRUT, page
from _s15_06 import eq, write

from chb.figlib import FULL, figure, tint

SAY = (("A", ("Two grams of CO and one gram", r"of O$_2$ become two grams of CO$_2$.")), ("B", ("Two molecules of CO and one", r"of O$_2$ become two of CO$_2$.")),
       ("C", (r"Two CO and one O$_2$ hang together", r"as one block, and it becomes CO$_2$.")), ("D", ("Two moles of CO and one mole", r"of O$_2$ become two moles of CO$_2$.")))


@figure("s15-06-check-read-aloud", size=(FULL, 1.85), kind="drawing",
        alt="The equation 2 CO plus O2 to 2 CO2, and four sentences. A: two grams of CO and one gram of O2 become two grams of CO2. B: two molecules of CO and one of O2 become two of CO2. "
            "C: two CO and one O2 hang together as one block, and it becomes CO2. D: two moles of CO and one mole of O2 become two moles of CO2.")
def f(c):
    page(c, FULL, 1.85)
    write(c, 6.75, 4.25, eq("2 CO + O2 -> 2 CO2"), "Large")
    for k, (name, lines) in enumerate(SAY):
        x, y = 0.2 + 6.65 * (k % 2), 2.15 - 1.95 * (k // 2)
        c.rounded_rect(x, y, x + 6.45, y + 1.6, 0.14, color=GREY, width=0.9, fill=tint(GREY, 0.95))
        c.text((x + 0.42, y + 0.8), name, color=MARK, size="large")
        for j, t in enumerate(lines):
            c.text((x + 0.8, y + 1.02 - 0.44 * j), STRUT + t, pos="right", gap=1)
