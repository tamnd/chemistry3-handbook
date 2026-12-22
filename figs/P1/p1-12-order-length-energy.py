"""P1, Chapter 12, fig:mag-order-length-energy. The bond order against the measured length and the measured energy."""

from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = (("N", 3, 109.8, 945.4), ("O", 2, 120.8, 498.4), ("F", 1, 141.2, 158.8))


@figure("p1-12-order-length-energy", size=(FULL, 2.45), kind="graph",
        alt="Two graphs against the bond order 1, 2 and 3 for F2, O2 and N2. The length falls: 141.2, 120.8 and 109.8 "
            "picometres. The energy to break the bond rises: 158.8, 498.4 and 945.4 kilojoules per mole. The points do not "
            "lie on straight lines through zero.")
def order_length_energy(c):
    for left, col, k, lo, hi, ticks, unit, name in (
            (0.0, DOWN, 2, 100, 150, (100, 110, 120, 130, 140, 150), "pm", "d"),
            (7.3, UP, 3, 0, 1050, (0, 200, 400, 600, 800, 1000), "kJ/mol", "D")):
        f = ph.Frame(c, (0, 3.6), (lo, hi), box=(left, 0, left + 4.9, 4.3))
        f.axes(r"\text{order}", name, "", unit, xticks=(1, 2, 3), yticks=ticks, grid=False)
        for atom, order, *v in DATA:
            y = v[k - 2]
            c.point(f(order, y), r=2.4, color=col)
            c.label(f(order, y), rf"\mathrm{{{atom}_2}}\ \ {y}", pos="above" if k == 2 else ("left" if order == 3 else "above"),
                    gap=4, size="footnotesize")
