"""E1, Chapter 5, fig:tea-four-hundred. How many servings of the EFSA page have 400 mg together."""

from _e1_05 import COFFEE, TEA, lines, mug, page, quad, say

from chb.figlib import FULL, figure

EACH = (("filter coffee, 90 mg", 90, "4.4"), ("espresso, 80 mg", 80, "5"), ("black tea, 50 mg", 50, "8"), ("can of energy drink, 80 mg", 80, "5"))
assert [f"{400 / m:.2g}" for _, m, _ in EACH] == [n for _, _, n in EACH]


@figure("e1-05-four-hundred", size=(FULL, 2.95), kind="graph",
        alt="Four rows of cups that each have 400 mg of caffeine together: 4.4 filter coffees of 90 mg, 5 espressos of 80 mg, 8 black teas of 50 mg, 5 cans of 80 mg.")
def four_hundred(c):
    page(c, FULL, 2.95)
    for i, (name, m, n) in enumerate(EACH):
        y = 5.6 - 1.4 * i
        a, b = name.split(", ")
        lines(c, 0.1, y + 0.72, (a, b), pos="right", step=0.4)
        count = 400 / m
        for k in range(int(-(-count // 1))):
            x = 5.3 + 0.95 * k
            part = min(1, count - k)
            if i == 3:
                quad(c, x - 0.24, y, x + 0.24, y + 0.95, fill="#8FB2EE", colour="ink", width=1.0)
                c.segment((x - 0.16, y + 1.0), (x + 0.16, y + 1.0), color="muted", width=1.4)
            else:
                s = (0.62, 0.45, 0.62)[i]
                mug(c, x, y, s, 0.95 * s / 0.62, 0.8 * part, (COFFEE, COFFEE, TEA)[i], handle=False)
        say(c, 13.4, y + 0.4, n, pos="left")
    say(c, 0.1, 0.55, r"\textbf{400 mg on one day:} no safety concern for healthy adults who are not pregnant, EFSA 2015", pos="right")
