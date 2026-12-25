"""I2, Chapter 9, fig:hsb-check-bars. Two pairs without names: P is cadmium(II) with iodide, Q is magnesium with fluoride."""

from _i2_09 import FREEDOM, HEAT, STRUT, bar, page, push

from chb.figlib import FULL, figure


@figure("i2-09-check-heat-or-freedom", size=(FULL, 1.55), aspect="auto", kind="graph",
        alt="Bars for two pairs. P: heat 9.6 forwards, freedom 3.4 forwards. Q: heat 13.0 backwards, freedom 24.7 forwards.")
def check_bars(c):
    page(c, FULL, 1.55)
    x0, k = 5.2, 0.23
    c.segment((x0, 0.3), (x0, 3.1), width=0.9)
    assert [round(v, 1) for v in push("Cd2+", "I")] == [13.0, 9.6, 3.4] and [round(v, 1) for v in push("Mg2+", "F")] == [11.7, -13.0, 24.7]
    for name, m, x, y in (("P", "Cd2+", "I", 2.45), ("Q", "Mg2+", "F", 0.95)):
        _, heat, free = push(m, x)
        c.text((0.5, y), r"\textbf{" + name + "}", gap=0)
        bar(c, x0, y + 0.24, heat, k, HEAT, "H", 0.42)
        bar(c, x0, y - 0.24, free, k, FREEDOM, "S", 0.42)
    c.arrow((x0 + 0.15, 3.5), (x0 + 2.0, 3.5), width=1.2)
    c.text((x0 + 2.15, 3.5), STRUT + "forwards", pos="right", gap=0)
