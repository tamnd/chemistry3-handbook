"""P3, Chapter 8, fig:fug-first-slope. The first 40 bar at 25 degrees with the straight lines 1 + Bp/(RT)."""

from _p3_08 import COL, LINES, LOW, TEX, R, dot, look, page, physics, words

from chb.figlib import FULL, figure

T = 298.15


@figure("p3-08-first-slope-is-b", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="pV/(RT) from 0 to 40 bar. Four straight lines leave from 1: hydrogen and helium go up a little, nitrogen goes down a little, and carbon dioxide goes down to 0.80. The "
            "measured points of the first three lie on their lines at 20 and 40 bar. Those of carbon dioxide lie below, at 0.89 and 0.76.")
def slope(c):
    page(c, FULL, 3.1)
    f = physics.Frame(c, (0, 40), (0.75, 1.05), box=(1.2, 1.1, 9.6, 6.9))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0.8, 0.9, 1.0), yticklabels=["0.80", "0.90", "1.00"])
    for g, dy in (("H2", 0.2), ("He", -0.06), ("N2", -0.16), ("CO2", 0.05)):
        B = look(LOW[g], T)
        s = B / 1000 / (R * T)
        c.segment(tuple(f(0, 1)), tuple(f(40, 1 + 40 * s)), color=COL[g], width=1.6)
        for p, v, _ in LINES[g, T]:
            if p <= 40:
                dot(c, f(p, p * v / (R * T)), COL[g], 0.09)
        y = f(0, 1 + 40 * s)[1] + dy
        words(c, 9.8, y, TEX[g], COL[g], pos="right")
        words(c, 10.7, y, (f"$B = {B:+.1f}$" if abs(B) < 100 else f"$B = {B:.0f}$").replace("+", "{+}") , COL[g], pos="right")
    words(c, 9.8, 7.4, r"$B$ in cm³/mol", "mutedtext", pos="right")
    words(c, 0.1, 7.35, r"$pV_\mathrm{m}/(RT)$", "mutedtext", pos="right")
    words(c, 5.4, 0.35, "pressure in bar")
