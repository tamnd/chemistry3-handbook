"""A2, Chapter 7, fig:shi-two-neighbours-add. The shifts of CH4, CH3Cl, CH2Cl2 and CHCl3, with a line of equal steps."""

from _a2_07 import FULL, GREY, PROTON, STRUT, axes, figure, page

SHIFTS = (0.22, 3.0, 5.30, 7.26)
NAMES = ("CH$_{4}$", "CH$_{3}$Cl", "CH$_{2}$Cl$_{2}$", "CHCl$_{3}$")


@figure("a2-07-two-neighbours-add", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph of the shift against the number of chlorine atoms on one carbon atom. The points are methane 0.22, chloromethane 3.0, "
            "dichloromethane 5.30 and trichloromethane 7.26. A dashed line with equal steps goes above them and reaches 8.6.")
def add(c):
    page(c, FULL, 2.9)
    at = axes(c, (1.3, 12.9, 1.2, 6.75), (-0.3, 3.5), (0, 9), range(4), (0, 2, 4, 6, 8), "chlorine atoms on the carbon atom", "shift in ppm")
    step = SHIFTS[1] - SHIFTS[0]
    steps = [round(b - a, 2) for a, b in zip(SHIFTS, SHIFTS[1:], strict=False)]
    assert steps == [2.78, 2.30, 1.96]
    c.segment(at(0, SHIFTS[0]), at(3, SHIFTS[0] + 3 * step), color=GREY, width=1.1, dash="dashed")
    c.text((at(1.7, 0)[0], at(0, 6.4)[1]), STRUT + "equal steps", color=GREY, pos="left", gap=0)
    for n, (v, name) in enumerate(zip(SHIFTS, NAMES, strict=True)):
        x, y = at(n, v)
        if n > 1:
            c.segment((x, y), at(n, SHIFTS[0] + n * step), color=PROTON, width=0.7, dash="dotted")
        c.circle((x, y), 0.12, color=PROTON, fill=PROTON)
        c.text((x + (0.25 if n else 0.75), y - 0.2 if n else y + 0.12), STRUT + f"{name}  {v:.2f}" if v != 3.0 else STRUT + f"{name}  3.0", pos="right", gap=0)
