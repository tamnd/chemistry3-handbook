"""I2, Chapter 7, fig:hmp-check-explains. Five statements to sort by size and charge, by the shelves, or by both."""

from _i2_07 import METAL, page, say, table
from chb.figlib import FULL, figure


@figure("i2-07-check-what-explains", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table to fill in. Four observations: zinc gives out more heat than calcium; cobalt gives out more than manganese; nickel gives out more than zinc; manganese gives out less than chromium. Three empty columns: size, the shelves, "
            "both.")
def check_what_explains(c):
    page(c, FULL, 2.75)
    xs = (0.2, 8.95, 10.75, 12.55)
    y = table(c, xs, 6.5, ("what the table shows", "size", "shelves", "both"), [[""] * 4] * 4, step=1.3)
    for k, (a, b) in enumerate((("A", "Zinc gives out more heat than calcium."), ("B", "Cobalt gives out more heat than manganese."), ("C", "Nickel gives out more heat than zinc."),
                                ("D", "Manganese gives out less heat than chromium."))):
        at = y + 1.3 * (3.5 - k)
        say(c, 0.2, at, a, pos="right", bold=True)
        say(c, 0.7, at, b, pos="right", small=True)
        for x in xs[1:]:
            c.rounded_rect(x - 0.27, at - 0.27, x + 0.27, at + 0.27, 0.05, color=METAL, width=1.1, fill="white")
