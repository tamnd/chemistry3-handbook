"""F2, Chapter 2, fig:lbl-ln-p-line. The logarithm of the vapour pressure of ethanol against 1/T, and the way to the flash point."""

import math

from _f2_label import MARK

from chb.figlib import FULL, figure

A, B = (-7.0, 1.0), (29.2, 10.0)
NEED = 0.033 * 101.325


@figure("f2-02-ln-p-line", size=(FULL * 0.85, 2.9), kind="graph",
        alt="A straight line that falls from left to right. The lower axis is 1000/T from 3.2 to 3.9 per kelvin, the left axis is the logarithm of the pressure "
            "in kPa from \u22120.5 to 3. The dots are at 29.2 °C with 2.30 and at \u22127 °C with 0. A path starts at 1.21 on the left axis, meets the line and goes "
            "down to 3.52, which is 11 °C.")
def ln_p(c):
    c.view(0, 11.4, 0, 7.4)

    def q(t, v):
        return 1.5 + (1000 / (t + 273.15) - 3.2) / 0.7 * 9.2, 1.5 + (v + 0.5) / 3.5 * 5.2
    a, b = 1 / (A[0] + 273.15), 1 / (B[0] + 273.15)

    def temp(v):
        return 1 / (a + v / math.log(10) * (b - a)) - 273.15
    x0, y0 = 1.5, 1.5
    c.segment((x0, y0), (10.9, y0), width=1.0)
    c.segment((x0, y0), (x0, 6.9), width=1.0)
    for k in range(32, 40):
        x = 1.5 + (k / 10 - 3.2) / 0.7 * 9.2
        c.segment((x, y0), (x, y0 - 0.12), width=0.8)
        if k % 2 == 0:
            c.text((x, y0 - 0.42), f"{k / 10:.1f}", size="small", gap=0)
    for v in (0, 1, 2, 3):
        y = q(0, v)[1]
        c.segment((x0, y), (x0 - 0.12, y), width=0.8)
        c.text((x0 - 0.3, y), str(v), pos="left", size="small", gap=0)
    c.label((6.2, 0.45), r"1000\,\mathrm{K}/T", pos="center")
    c.label((0.45, 7.05), r"\ln (p/\mathrm{kPa})", pos="right")
    c.segment(q(temp(2.95), 2.95), q(temp(-0.42), -0.42), color="accent", width=1.8)
    v = math.log(NEED)
    t = temp(v)
    assert round(t) == 11 and round(v, 2) == 1.21
    p = q(t, v)
    c.arrow((x0, p[1]), p, color=MARK, width=1.4)
    c.arrow(p, (p[0], y0), color=MARK, width=1.4)
    c.text((x0 + 0.2, p[1] + 0.28), "3.3 kPa, the lower limit", pos="right", size="small", color=MARK, gap=0)
    c.text((p[0] + 0.15, y0 + 0.32), "11 °C", pos="right", color=MARK, gap=0)
    for (s, pr), words in ((A, "\u22127 °C, 1 kPa"), (B, "29.2 °C, 10 kPa")):
        c.circle(q(s, math.log(pr)), 0.13, fill="accent", color=None)
        c.text((q(s, 0)[0] + 0.2, q(s, math.log(pr))[1] + 0.25), words, pos="right", size="small", gap=0)
