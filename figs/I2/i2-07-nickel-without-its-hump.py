"""I2, Chapter 7, fig:hmp-without. Nickel and zinc as measured, and with nickel moved down to the line."""

from _i2_07 import HUE, frame, given, line, mark, page, panel, say
from chb.figlib import FULL, figure


@figure("i2-07-nickel-without-its-hump", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Two panels on a scale from 2800 to 3000 kJ/mol. As measured: nickel 2984 and zinc 2937, nickel is 47 ahead. With nickel on the line: 2858 and 2937, now zinc is 79 ahead.")
def nickel_without_its_hump(c):
    page(c, FULL, 2.85)
    for k, (title, nickel, words) in enumerate((("as measured", given("Ni"), "nickel is 47 ahead"), ("nickel moved to the line", line(8), "zinc is 79 ahead"))):
        x0 = 0.1 + 6.7 * k
        panel(c, x0, 0.1, x0 + 6.55, 7.1)
        say(c, x0 + 3.3, 6.75, title, hue="muted")
        g = frame(c, (0, 2), (2800, 3010), (x0 + 1.25, 1.5, x0 + 6.3, 5.9))
        g.axes("", "", xticks=(), yticks=(2800, 2850, 2900, 2950, 3000), over=0.0, grid=False)
        for j, (metal, value) in enumerate((("Ni", nickel), ("Zn", given("Zn")))):
            x, y = g(0.5 + j, value)
            c.segment((x - 0.75, y), (x + 0.75, y), color=HUE[metal], width=3.0)
            mark(c, (x, y), metal, 0.14)
            say(c, x, y + 0.42, f"{value:.0f}", bold=True, hue=HUE[metal])
            say(c, x, 1.1, "nickel" if metal == "Ni" else "zinc")
        if k:
            x, y = g(0.5, given("Ni"))
            c.segment((x - 0.75, y), (x + 0.75, y), color=HUE["Ni"], width=1.0, dash="dashed")
            c.arrow((x, y - 0.1), (x, g(0, line(8))[1] + 0.75), color=HUE["Ni"], width=1.3)
            say(c, x + 0.15, 4.25, "$-126$", pos="right", hue=HUE["Ni"])
        say(c, x0 + 3.75, 0.5, words, bold=True)
