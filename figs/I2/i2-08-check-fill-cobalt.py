"""I2, Chapter 8, fig:mlo-check-cobalt. Three fillings of the ladder for the cobalt(III) ion with six ammonia."""

from _i2_08 import COLOURS, LEVELS, flight, ladder, page, panel
from chb.figlib import FULL, figure


@figure("i2-08-check-fill-cobalt", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="Three ladders with electrons. A: the six low levels full, t2g with four electrons in the way two, one, one, and one electron in each e g star level. B: the six low levels full, t2g full with six, e g star empty. C: the "
            "three lowest-lying floors hold six electrons only, one in each level, and nothing above.")
def check_fill_cobalt(c):
    page(c, FULL, 2.5)
    for x, letter in ((2.3, "A"), (6.7, "B"), (11.1, "C")):
        panel(c, x - 2.12, 0.1, x + 2.12, 6.2)
        c.text((x - 1.8, 5.8), rf"\strut \textbf{{{letter}}}", gap=0)
    ladder(c, 2.0, 0.6, 18, k=1.48, floors=range(5))
    ladder(c, 6.4, 0.6, 18, "low", k=1.48, floors=range(5))
    for i, ((name, count, h), hue) in enumerate(zip(LEVELS[:5], COLOURS, strict=False)):
        _, b = flight(c, 10.8, 0.6 + 1.48 * h, count, hue, ["u"] * count if i < 3 else [], side=0.34)
        c.label((b + 0.12, 0.6 + 1.48 * h), rf"\mathrm{{{name}}}", pos="right", gap=0, color=hue, size="footnotesize")
