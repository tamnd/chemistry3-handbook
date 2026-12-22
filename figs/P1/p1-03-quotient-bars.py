"""P1, Chapter 3, fig:lim-quotient-bars. Amount divided by coefficient for the soda and the acid of the five glasses."""

from _p1_03 import ACID, ACIDS, SODA, SODA_G, molar

from chb.figlib import FULL, figure, tint

SODA_Q = 1000 * SODA_G / molar("NaHCO3") / 3                    # mmol
QS = [1000 * a / molar("C6H8O7") for a in ACIDS]
assert round(SODA_Q, 2) == 7.94 and [round(q, 2) for q in QS] == [2.60, 5.20, 7.81, 10.41, 15.61]

ALT = ("Five pairs of bars, one for each glass, in mmol. The bar of the soda is 7.94 in each. The bar of the acid is "
       "2.60, 5.20, 7.81, 10.41 and 15.61. The shorter bar of each pair is filled: the acid in the glasses 1 to 3, the "
       "soda in the glasses 4 and 5.")


@figure("p1-03-quotient-bars", size=(FULL, 2.35), alt=ALT, kind="graph")
def quotient_bars(c):
    k, step, w = 0.235, 2.7, 0.8
    c.segment((-0.35, 0), (4 * step + 2.1, 0), width=0.9)
    for i, q in enumerate(QS):
        x = step * i
        for dx, value, colour, name in ((0, SODA_Q, SODA, "soda"), (w + 0.15, q, ACID, "acid")):
            rules = value == min(SODA_Q, q)
            c.path([(x + dx, 0), (x + dx + w, 0), (x + dx + w, k * value), (x + dx, k * value)], closed=True,
                   color=colour, width=0.9, fill=tint(colour, 0.45) if rules else "white",
                   dash="solid" if rules else "dashed")
            c.text((x + dx + w / 2, k * value + 0.2), f"{value:.2f}", color=colour, size="footnotesize")
            c.text((x + dx + w / 2, -0.25), name, color=colour, size="footnotesize")
        c.text((x + w + 0.07, -0.68), f"glass {i + 1}")
