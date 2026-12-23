"""P3, Chapter 13, fig:sqz-problem-wrong-table. A page with a table that cannot be right."""

import math

from _p3_13 import K, R, ROSE, T25, ammonia_heat, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
def wrong(t):
    return K(T25) * math.exp(-1000 * ammonia_heat(T25) / R * (1 / T25 - 1 / (t + 273.15)))


assert [f"{wrong(t):.1e}" for t in (25, 100, 200, 300)] == ["5.4e+05", "9.3e+08", "4.8e+11", "2.8e+13"]


@figure("p3-13-problem-wrong-table", size=(FULL, 1.9), kind="drawing",
        alt="A page from an invented notebook. The heat is minus 91.8 kilojoules per mole. K is 5.4 times ten to the 5 at 25 "
            "degrees Celsius, 9.3 times ten to the 8 at 100, 4.8 times ten to the 11 at 200 and 2.8 times ten to the 13 at "
            "300.")
def problem_wrong_table(c):
    page(c, FULL, 1.9)
    c.path([(0.5, 0.3), (12.9, 0.3), (12.9, 4.5), (0.5, 4.5)], closed=True, fill="#FBF7EC", color="#8A7B52", width=0.9)
    c.segment((1.4, 0.3), (1.4, 4.5), color=ROSE, width=0.7)
    c.text((1.7, 3.85), "$\\mathrm{N_2 + 3\\,H_2 \\rightleftharpoons 2\\,NH_3}, \\quad \\Delta H^\\circ = -91.8$ kJ/mol", pos="right", gap=0)
    c.segment((1.7, 2.1), (12.6, 2.1), color="#8A7B52", width=0.7)
    words(c, (1.7, 2.6), "temperature", pos="right", gap=0)
    c.text((1.7, 1.3), "$K$", pos="right", gap=0)
    for k, (t, v) in enumerate(((25, "5.4\\times10^{5}"), (100, "9.3\\times10^{8}"), (200, "4.8\\times10^{11}"), (300, "2.8\\times10^{13}"))):
        x = 5.2 + 2.15 * k
        words(c, (x, 2.6), f"{t} °C")
        c.text((x, 1.3), f"${v}$")
