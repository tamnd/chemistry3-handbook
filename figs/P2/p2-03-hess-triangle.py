"""P2, Chapter 3, fig:hea-hess-triangle. Carbon to carbon dioxide in one step and through carbon monoxide, to scale."""

from _p2_03 import HEAT_OUT, hf, step

from chb.figlib import WIDE, figure

UNIT = 80.0              # kJ/mol for one centimetre of the drawing
CO, CO2 = hf("CO(g)"), hf("CO2(g)")
assert (CO, CO2, round(CO2 - CO, 2)) == (-110.52, -393.51, -282.99)


@figure("p2-03-hess-triangle", size=(WIDE, 2.9), kind="energy-profile",
        alt="A ladder of enthalpy, to scale. Graphite and oxygen stand on top. A long arrow goes down by 393.51 kilojoules for "
            "each mole to carbon dioxide. Beside it a dashed arrow goes down by 110.52 to carbon monoxide and half an oxygen, "
            "and a second arrow by 282.99 to carbon dioxide.")
def hess_triangle(c):
    top, mid, low = 0.0, CO / UNIT, CO2 / UNIT
    step(c, 0, 10, top, r"\mathrm{C(graphite) + O_2(g)}")
    step(c, 5.0, 10, mid, r"\mathrm{CO(g) + \frac{1}{2}\,O_2(g)}", pos="below left")
    step(c, 0, 10, low, r"\mathrm{CO_2(g)}", pos="below")
    for x, y0, y1, dash in ((2.0, top, low, None), (8.6, top, mid, "dashed"), (8.6, mid, low, None)):
        c.arrow((x, y0), (x, y1), color=HEAT_OUT, width=1.2, **({"dash": dash} if dash else {}))
        c.label((x + 0.1, (y0 + y1) / 2), rf"{(y1 - y0) * UNIT:.2f}", pos="right", color=HEAT_OUT)
    c.arrow((-0.5, low), (-0.5, top + 0.5), width=0.9)
    c.label((-0.5, top + 0.5), r"H\ (\mathrm{kJ/mol})", pos="above")
