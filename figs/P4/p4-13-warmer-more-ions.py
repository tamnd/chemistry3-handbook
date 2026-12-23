"""P4, Chapter 13, fig:jum-warmer-more-ions. The ions of pure water between 0 and 100 °C (iapws2024, Table 3, 0.1 MPa)."""

from _p4_13 import FULL, PUSH, USED, dots, frame, np, page

from chb.figlib import figure

T, PKW = (0, 25, 50, 75, 100), (14.95, 13.99, 13.26, 12.70, 12.25)
IONS = [1e6 * 10 ** (-p / 2) for p in PKW]             # µmol/L
assert [round(v, 2) for v in IONS] == [0.03, 0.10, 0.23, 0.45, 0.75] and round(IONS[2] / IONS[1], 1) == 2.3
_fit = np.polyfit(T, np.log(IONS), 3)


@figure("p4-13-warmer-more-ions", size=(FULL, 2.6), kind="graph",
        alt="The concentration of hydrogen ions in pure water against the temperature from 0 to 100 degrees, in micromoles in a litre: 0.03, 0.10, 0.23, 0.45 and 0.75. The points lie on a rising curve. An "
            "arrow shows that a jump of the temperature goes up the curve.")
def ions(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 100), (0, 0.8), (1.3, 1.05, 11.9, 5.6))
    f.axes("\\mathrm{temperature}", "[\\mathrm{H^+}]", "°C", "µmol/L", xticks=(0, 25, 50, 75, 100), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.3)
    law = lambda t: float(np.exp(np.polyval(_fit, t)))
    f.curve(law, 0, 100, color=USED, width=1.8)
    dots(c, f, T, IONS, "ink", 2.3)
    c.path([tuple(f(25, 0.13)), tuple(f(25, 0.40)), tuple(f(49, 0.40)), tuple(f(49.7, 0.26))], color=PUSH, width=1.6, arrow="->")
    c.text(f(2, 0.5), "from 25 to 50 °C: 2.3 times as many", pos="right", gap=0, color=PUSH)
