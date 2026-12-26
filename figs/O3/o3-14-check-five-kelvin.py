"""O3, Chapter 14: check five kelvin."""

from _o3_14 import limit
from _o3_14_draw import FULL, page, axes, GREY, measured, np, words, figure


@figure("o3-14-check-five-kelvin", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The largest pass in kJ/mol against the temperature from 0 to 160 K, as one curve. Three points on it carry the "
            "letters X at 5 K, Y at 60 K and Z at 150 K.")
def check_five_kelvin(c):
    page(c, FULL, 2.6)
    at = axes(c, (1.3, 12.6, 1.35, 5.75), (0, 160), (0, 30), [0, 20, 40, 60, 80, 100, 120, 140, 160], [0, 5, 10, 15, 20, 25, 30], "temperature in K", "largest pass in kJ/mol")
    for v in (5, 10, 15, 20, 25):
        c.segment(at(0, v), at(160, v), color="muted", width=0.5)
    t = np.linspace(2, 160, 159)
    c.path([at(a, float(limit(a))) for a in t], color=GREY, width=1.6)
    for a, n in ((5.0, "X"), (60.0, "Y"), (150.0, "Z")):
        p = at(a, float(limit(a)))
        measured(c, *p, r=0.1)
        words(c, p[0] - (0.0 if a < 9 else 0.25), p[1] + 0.35, n)
