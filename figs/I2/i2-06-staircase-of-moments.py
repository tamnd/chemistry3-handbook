"""I2, Chapter 6, fig:spn-staircase. The moment that n single electrons give, with nine measured salts on the steps."""

from _i2_06 import (
    ALUM,
    CYAN,
    GREY,
    HUE,
    MAGNETS,
    MOMENTS,
    TWIN,
    frame,
    mark,
    page,
    say,
    spin_only,
)
from chb.figlib import FULL, figure

STEPS = ((TWIN["Mn"], "Mn", -0.24), (TWIN["Fe"], "Fe", 0.0), (TWIN["Co"], "Co", 0.0), (TWIN["Ni"], "Ni", 0.0), ("CuSO4.5H2O", "Cu", -0.2), (CYAN, "Fe", 0.2), ("KCr(SO4)2.12H2O", "Cr", -0.3),
         (ALUM, "Fe", 0.24), ("Gd2(SO4)3.8H2O", "Gd", 0.0))


@figure("i2-06-staircase-of-moments", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A staircase with the steps 0, 1.73, 2.83, 3.87, 4.90, 5.92, 6.93 and 7.94 for 0 to 7 single electrons. Measured points near room temperature lie on the steps for chromium, manganese, iron(III) and gadolinium, a little above for copper "
            "and nickel, and higher for iron(II), cobalt(II) and iron(III) with cyanide.")
def staircase_of_moments(c):
    page(c, FULL, 2.9)
    g = frame(c, (-0.5, 7.5), (0, 8.6), (1.1, 1.15, 13.1, 6.8))
    g.axes("", "", xticks=tuple(range(8)), yticks=(0, 2, 4, 6, 8), over=0.15, grid=False)
    say(c, 7.1, 0.3, "single electrons", hue="muted")
    say(c, 1.1, 7.1, "moment", pos="right", hue="muted")
    for n in range(8):
        a, b = g(n - 0.45, spin_only(n)), g(n + 0.45, spin_only(n))
        c.segment(a, b, color=GREY, width=2.2)
        if n:
            say(c, (a[0] + b[0]) / 2, a[1] - 0.32, f"{spin_only(n):.2f}", hue="muted")
    for salt, metal, side in STEPS:
        n = MAGNETS[salt][1]
        p = g(n + side, MOMENTS[salt][-1])
        mark(c, p, metal, 0.12, hollow=salt == CYAN)
        words = {"Fe": "Fe(III)" if salt in (CYAN, ALUM) else "Fe(II)"}.get(metal, metal)
        say(c, p[0], p[1] + 0.36, words, hue=HUE[metal], small=True)
