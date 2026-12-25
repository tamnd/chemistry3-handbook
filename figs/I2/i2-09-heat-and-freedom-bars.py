"""I2, Chapter 9, fig:hsb-shares. The push of five pairs in two shares."""

from _i2_09 import FREEDOM, HEAT, STRUT, bar, ion, page, push

from chb.figlib import FULL, figure

PAIRS = (("Mg2+", "F"), ("Al3+", "F"), ("Fe3+", "F"), ("Hg2+", "Cl"), ("Hg2+", "I"))


@figure("i2-09-heat-and-freedom-bars", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Bars for five pairs. Magnesium, aluminium and iron(III) with fluoride: the bar of heat goes backwards, by 13.0, 4.6 and 10.0, and the bar of freedom forwards, by "
            "24.7, 44.6 and 44.5. Mercury with chloride: heat 23.0, freedom 18.7. Mercury with iodide: heat 71.5, freedom 5.0.")
def shares(c):
    page(c, FULL, 2.75)
    x0, k = 4.7, 0.098
    c.segment((x0, 0.35), (x0, 6.0), width=0.9)
    for j, (m, x) in enumerate(PAIRS):
        y = 5.4 - 1.14 * j
        total, heat, free = push(m, x)
        assert abs(total - heat - free) < 1e-9 and (heat < 0) == (x == "F")
        c.label((0.15, y), ion(m) + r",\ " + rf"\mathrm{{{x}^-}}", pos="right", gap=0)
        bar(c, x0, y + 0.2, heat, k, HEAT, "H")
        bar(c, x0, y - 0.2, free, k, FREEDOM, "S")
    c.arrow((x0 + 0.15, 6.4), (x0 + 2.2, 6.4), width=1.2)
    c.text((x0 + 2.35, 6.4), STRUT + "forwards", pos="right", gap=0)
    c.arrow((x0 - 0.15, 6.4), (x0 - 1.1, 6.4), width=1.2)
    c.text((x0 - 1.25, 6.4), STRUT + "backwards", pos="left", gap=0)
    c.text((13.3, 3.2), STRUT + "H: heat given", pos="left", gap=0, color=HEAT)
    c.text((13.3, 2.75), STRUT + "S: freedom won", pos="left", gap=0, color=FREEDOM)
