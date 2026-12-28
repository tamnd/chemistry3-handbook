"""T4, Chapter 6, Section 3. The curve for three gases with air. The still picture of the moving figure cnt-move-the-gas."""

from _t4_06 import CURVE, FULL, GREY, STEP, curve, figure, mark, page, says, the_map, trioxide, words

H = 3.0


@figure("t4-06-move-the-gas", size=(FULL, H), kind="graph",
        alt="A graph of the conversion at equilibrium in percent against the temperature from 400 to 700 degrees Celsius for three gases at 1 bar. With 5 percent of sulfur dioxide and 16 percent of oxygen the curve is highest and stands at 76 percent at 600 degrees. With 10 and 11 percent it stands at 70, and with 12 and 9 percent at 66 percent.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 9.3, 6.5))
    y = {5: 4.9, 10: 3.8, 12: 2.7}
    for so2, o2, ink, dash in ((5, 16, STEP, "solid"), (10, 11, CURVE, "solid"), (12, 9, GREY, "dashed")):
        curve(c, at, lambda t, a=so2, b=o2: trioxide(t, 1, a / 100, b / 100), 400, 700, ink, dash=dash)
        x = trioxide(600, 1, so2 / 100, o2 / 100)
        mark(c, *at(600, x), ink)
        c.segment((9.75, y[so2] + 0.2), (10.4, y[so2] + 0.2), color=ink, width=1.8, dash=dash)
        words(c, 10.5, y[so2] + 0.2, rf"{so2} \% SO₂, {o2} \% O₂", pos="right", colour=ink)
        words(c, 10.5, y[so2] - 0.22, rf"at 600 °C: {100 * x:.0f} \%", pos="right", colour=ink)
    says(c, 13.3, 7.15, "computed, 1 bar")
