"""P3, Chapter 11, fig:osm-food. A scale of water activity with foods, salt water and ice."""

import math

from _p3_11 import BRINE, HEAT, ICE, SUGAR, lna, page, rect, tint, words

from chb.figlib import FULL, figure

PHI = {3: 1.045, 5: 1.190}                                 # Pitzer, Peiper and Busey, 25 degrees


@figure("p3-11-jam-and-ham", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="An upright scale of water activity from 0.68 to 1. On the left foods: most foods above 0.95, cheese spread 0.95, salami 0.82, soy sauce 0.80, peanut butter 0.70. On the right salt water: sea water 0.98, 3 moles in a kilogram 0.89, 5 moles 0.81, all the salt it can hold 0.76, and ice at minus 10 degrees 0.91 and at minus 20 degrees 0.82. A line at 0.93 is the least that Clostridium botulinum needs.")
def food(c):
    page(c, FULL, 3.5)
    x = 6.4
    def y(a):
        return 0.55 + (a - 0.68) * 24.0
    salt = {m: math.exp(-p * 2 * 0.018015 * m) for m, p in PHI.items()}
    assert round(salt[3], 2) == 0.89 and round(salt[5], 2) == 0.81
    cold = {t: math.exp(lna(t)) for t in (10, 20)}
    assert round(cold[10], 2) == 0.91 and round(cold[20], 2) == 0.82
    for k in range(32):                                    # the scale, darker where there is more free water
        a = 0.68 + 0.01 * k
        rect(c, x - 0.4, y(a), x + 0.4, y(a + 0.01), tint("#0D7C72", 0.95 - 0.02 * k), None)
    rect(c, x - 0.4, y(0.68), x + 0.4, y(1.0), None, "ink", 1.0)
    for a in (0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0):
        c.segment((x - 0.4, y(a)), (x - 0.24, y(a)), color="ink", width=0.8)
        words(c, x + 0.08, y(a) - (0.17 if a == 1.0 else 0), f"{a:.2f}", size="footnotesize")
    def mark(a, side, text, col, shift=0.0, far=1.0):
        s = -1 if side == "left" else 1
        c.path([(x + 0.4 * s, y(a)), (x + 0.6 * s, y(a) + shift), (x + far * s, y(a) + shift)], color=col, width=1.0)
        words(c, x + (far + 0.1) * s, y(a) + shift, text, col, pos=side)
    rect(c, x - 0.78, y(0.95), x - 0.56, y(1.0), tint(SUGAR, 0.4), SUGAR, 0.8)
    words(c, x - 1.1, y(0.98), "most foods, above 0.95", SUGAR, pos="left")
    for a, t, d in ((0.95, "cheese spread, 0.95", 0.0), (0.82, "salami, 0.82", 0.12), (0.80, "soy sauce, 0.80", -0.12), (0.70, "peanut butter, 0.70", 0.0)):
        mark(a, "left", t, SUGAR, d)
    mark(0.93, "left", "least for the germ of bad cans, 0.93", HEAT, -0.05)
    for a, t, d in ((0.9815, "sea water, 0.98", 0.0), (salt[3], "salt water, 3 mol/kg, 0.89", -0.1), (salt[5], "salt water, 5 mol/kg, 0.81", -0.12), (0.758, "all the salt it can hold, 0.76", 0.0)):
        mark(a, "right", t, BRINE, d)
    mark(cold[10], "right", "ice at −10 °C, 0.91", ICE, 0.1)
    mark(cold[20], "right", "ice at −20 °C, 0.82", ICE, 0.17)
    words(c, x, y(1.0) + 0.4, r"$a_\mathrm{w}$")
    words(c, x - 1.1, y(1.0) + 0.4, "foods", "mutedtext", pos="left")
    words(c, x + 1.1, y(1.0) + 0.4, "salt water and ice", "mutedtext", pos="right")
