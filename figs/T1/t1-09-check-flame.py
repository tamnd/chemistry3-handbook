"""T1, Chapter 9, check question of Section 4. Three curves of the heat in the smoke, without names."""

from _t1_09 import ENERGY, FULL, LOW, SMOKE, WATER, curve, figure, page, plot, smoke_heat, words

H = 2.8


@figure("t1-09-check-flame", size=(FULL, H), kind="graph",
        alt="A graph of the heat in the smoke of one mole of methane against its temperature from 0 to 2500 degrees Celsius. Three curves called P, Q and R begin together at 25 degrees. P is the steepest and R the flattest. A level red line at 802 kilojoules crosses P at 1207 degrees, Q at 1515 and R at 2053, but the temperatures are not written.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 12.4, 5.9), (0, 2500), (0, 1000), (0, 500, 1000, 1500, 2000, 2500), (0, 200, 400, 600, 800, 1000), "temperature of the smoke, °C", "heat in the smoke, kJ", grid=True)
    for name, e, end, colour, dash in (("P", 1.0, 1470, WATER, "solid"), ("Q", 0.5, 1840, "#4D7C0F", "dashed"), ("R", 0.0, 2480, SMOKE, "solid")):
        curve(c, at, lambda t, e=e: smoke_heat(e, t), 25, end, colour, 2.0, dash)
        p = at(end, smoke_heat(e, end))
        words(c, p[0] + 0.05, p[1] + 0.25, name, colour=colour, size="large")
    c.segment(at(0, LOW), at(2500, LOW), color=ENERGY, width=1.6)
    words(c, at(60, 0)[0], at(0, LOW)[1] + 0.3, "802 kJ", pos="right", colour=ENERGY)
