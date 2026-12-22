"""F1, Chapter 6, fig:var-water-tables. The five readings of the density of water that solve the bottle."""

from _f1_06 import ALPHA, HOLD_P, HOLD_T, KAPPA, RHO_P, RHO_T

from chb.figlib import FULL, figure, table

FALL, GAIN = RHO_T[24] - RHO_T[26], RHO_P[11] - RHO_P[1]
assert (round(FALL, 3), round(GAIN, 3)) == (0.513, 0.451)


@figure("f1-06-water-tables", size=(FULL, 1.85), kind="drawing",
        alt="Two small tables of the density of water. On the left the pressure is held at 1 bar: 997.299 at 24, 997.047 at 25 and "
            "996.786 kilograms per cubic metre at 26 degrees Celsius, a loss of 0.513 on two kelvin. On the right the temperature is "
            "held at 25 degrees: 997.047 at 1 bar and 997.498 at 11 bar, a gain of 0.451 on ten bar. From the left table alpha is 2.57 "
            "times ten to the minus four per kelvin, from the right one kappa is 4.52 times ten to the minus five per bar.")
def water_tables(c):
    for x, head, rows, name, color, words, result in (
            (0.0, r"$t$ (°C)", [(str(t), f"{RHO_T[t]:.3f}") for t in (24, 25, 26)], "1 bar held", HOLD_P, f"−{FALL:.3f}|on 2 K",
             rf"\alpha_V = {1e4 * ALPHA:.2f}\times 10^{{-4}}\ \mathrm{{K^{{-1}}}}"),
            (8.0, r"$p$ (bar)", [(str(b), f"{RHO_P[b]:.3f}") for b in (1, 11)], "25 °C held", HOLD_T, f"+{GAIN:.3f}|on 10 bar",
             rf"\kappa_T = {1e5 * KAPPA:.2f}\times 10^{{-5}}\ \mathrm{{bar^{{-1}}}}")):
        t = table.Table(c, rows, head=[head, r"$\rho$ (kg/m³)"], at=(x, 0), widths=(1.4, 2.2))
        c.text((x + 1.8, 0.3), name, pos="center", color=color)
        y0, y1 = t.top - 0.27, t.bottom + 0.27
        c.arrow((x + 3.85, y0), (x + 3.85, y1), color=color, width=1.6)
        for up, part in zip((0.25, -0.25), words.split("|"), strict=True):
            c.text((x + 3.95, (y0 + y1) / 2 + up), part, pos="right", color=color, gap=0)
        c.label((x + 1.8, -2.75), result, pos="center", color=color)
