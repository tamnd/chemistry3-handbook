"""A1, Chapter 11, fig:cal-look-here. The two calibrations of the opening with what is left of each point below."""

from _a1_11 import ANALYTE, STRUT, W, dots, page, plot, rests
from _a1_11_two import CURVED, STRAIGHT, X, fit

from chb.figlib import FULL, figure


@figure("a1-11-look-here-first", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The two calibrations of the opening, small and grey, and below each one a larger blue plot of what is left. On the left the leftovers jump up and down without an order. "
            "On the right they make an arch: low at both ends and high in the middle. An arrow with the words look here points at the lower plots.")
def look(c):
    page(c, FULL, 3.1)
    for k, y in enumerate((STRAIGHT, CURVED)):
        x0 = 1.15 + k * W / 2
        f = plot(c, (x0, 5.3, x0 + 5.1, 7.3), (0, 11), (0, 0.7), (), (0, 0.6), "", "signal", grid=False)
        a, b, _, _, d = fit(y)
        f.curve(lambda t, a=a, b=b: a + b * t, 0.4, 10.6, color="muted", width=1.0)
        dots(f, X, y, "#6B7280", 0.06)
        g = plot(c, (x0, 1.0, x0 + 5.1, 4.0), (0, 11), (-0.04, 0.04), range(0, 11, 2), (-0.04, -0.02, 0, 0.02, 0.04), "amount of dye, mg/L", "what is left",
                 yl=("$-0.04$", "$-0.02$", "0", "0.02", "0.04"))
        rests(g, X, d)
        c.text((x0 + 2.75, 0.02 + 4.42), STRUT + ("no order" if k == 0 else "an arch"), pos="right", color=ANALYTE)
    c.arrow((W / 2 + 0.05, 5.75), (W / 2 + 0.05, 4.75), color=ANALYTE, width=2.2)
    c.text((W / 2 + 0.05, 6.05), STRUT + "look here", color=ANALYTE)
