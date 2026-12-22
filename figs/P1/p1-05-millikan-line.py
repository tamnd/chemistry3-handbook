"""P1, Chapter 5, fig:lin-millikan-line. The energy of the fastest electrons that light frees from sodium, against the
frequency. The six points were read by eye from the printed graph of millikan1917 (Fig. 29, page 228); each is good to
about 0.02 V. Millikan plots the voltage before the correction for the contact of two metals; the line meets the zero of
the true energy at 43.9e13 Hz, and this fixes the shift."""

from _p1_05 import H, QE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NU = (118.2, 95.9, 82.1, 74.1, 69.1, 54.9)              # 1e13 Hz
VOLT = (0.52, -0.39, -0.92, -1.30, -1.50, -2.06)        # V, as printed
SLOPE, NU0 = 0.04124, 43.9                              # V for 1e13 Hz, and 1e13 Hz, both printed
SHIFT = 2.52
E = [v + SHIFT for v in VOLT]
for n, e in zip(NU, E, strict=True):
    assert abs(SLOPE * (n - NU0) - e) < 0.035, (n, e, SLOPE * (n - NU0))
fit = ph.linear_fit(NU, E)
assert abs(fit(100) - fit(0) - 100 * SLOPE) < 0.1       # my own line through the six points
assert round(SLOPE * 1e-13 * QE * 1e34, 2) == 6.61 and abs(SLOPE * 1e-13 * QE / H - 1) < 0.004


@figure("p1-05-millikan-line", size=(WIDE, 2.75), kind="graph",
        alt="A graph of the energy of the fastest electrons in electronvolts against the frequency of the light in units of "
            "ten to the fourteen hertz. Six points for sodium lie on a straight line that starts at zero energy at 4.39 "
            "and reaches 3.04 electronvolts at 11.8. A dashed parallel line, moved to the right, stands for a metal that "
            "holds its electrons more tightly.")
def millikan_line(c):
    f = ph.Frame(c, (0, 12), (0, 3.5), box=(0, 0, 9.2, 4.6))
    f.axes("", "", xticks=range(0, 13, 2), yticks=(0, 1, 2, 3))
    c.text((4.6, -0.42), "frequency of the light, in units of 10¹⁴ Hz", pos="below", gap=3)
    c.text((0.1, 4.85), "energy of the fastest electrons, in eV", pos="right", gap=6)
    f.curve(lambda n: SLOPE * (10 * n - NU0), NU0 / 10, 12, color="accent", width=1.4)
    f.curve(lambda n: SLOPE * (10 * n - 85), 8.5, 12, color="muted", width=1.0, dash="dashed")
    c.points([f(n / 10, e) for n, e in zip(NU, E, strict=True)], color="ink", r=2.2)
    a, b = f(8, SLOPE * (80 - NU0)), f(9, SLOPE * (80 - NU0))
    d = f(9, SLOPE * (90 - NU0))
    c.path([a, b, d], color="ink", width=0.7)
    c.text((b[0], (b[1] + d[1]) / 2), "rises by 0.412 eV", pos="right", gap=3, size="footnotesize")
    c.text(f(6.75, 1.45), "sodium", pos="left", gap=3, color="accent")
    c.text(f(10.2, 0.5), "a metal with a", pos="right", gap=3, color="muted", size="footnotesize")
    c.text(f(10.2, 0.22), "tighter hold", pos="right", gap=3, color="muted", size="footnotesize")
    c.arrow(f(3.1, 0.75), f(4.25, 0.07), color="ink", width=0.7)
    c.text(f(3.1, 0.75), "no electron", pos="above", gap=11, size="footnotesize")
    c.text(f(3.1, 0.75), "below 4.39", pos="above", gap=2, size="footnotesize")
