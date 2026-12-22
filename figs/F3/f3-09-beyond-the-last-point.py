"""F3, Chapter 9, fig:fit-beyond-the-last-point. The silver electrode: a line through 0 to 45 °C and the readings up to 95 °C."""

import math

from _f3_09 import LINE, READ, REST, VOLT_E, VOLT_T, dots, fit, frame, near, straight, tint

from chb.figlib import WIDE, figure

F = fit(VOLT_T[:10], VOLT_E[:10])


def width(t):
    return F.u * math.sqrt(1 / F.n + (t - F.xm) ** 2 / F.sxx)


assert VOLT_T[9] == 45 and VOLT_T[-1] == 95 and near(F.at(95), 0.1778, 4) and near(VOLT_E[-1], 0.1651, 4)
assert near(1000 * width(95), 1.0, 1) and near(1000 * (F.at(95) - VOLT_E[-1]), 12.7, 1)
assert 0.9 < max(abs(1000 * d) for d in F.d) < 1.0


@figure("f3-09-beyond-the-last-point", size=(WIDE, 2.9), kind="graph",
        alt="Voltages of the silver electrode against the temperature. A line follows the ten filled points from 0 to 45 degrees and "
            "goes on, dashed, to 95 degrees with a narrow band. The seven open points beyond 45 degrees fall away below "
            "it, and at 95 degrees the electrode is 13 millivolts below the line.")
def beyond(c):
    f = frame(c, (0, 108), (0.16, 0.24), (0, 0, 9.2, 5.6), x="t", y=r"E^\circ", xunit="°C", yunit="V", xticks=(0, 15, 30, 45, 60, 75, 90),
              yticks=(0.16, 0.18, 0.20, 0.22, 0.24), grid=False)
    ts = [45 + 2 * k for k in range(27)]
    c.polygon([f(t, F.at(t) + width(t)) for t in ts] + [f(t, F.at(t) - width(t)) for t in reversed(ts)], fill=tint(LINE, 0.7),
              color=tint(LINE, 0.7), width=0.2)
    straight(f, F.a, F.b, 0, 45)
    straight(f, F.a, F.b, 45, 97, dash="dashed")
    dots(f, VOLT_T[:10], VOLT_E[:10], r=2.4)
    for t, e in zip(VOLT_T[10:], VOLT_E[10:], strict=True):
        f.point(t, e, color=READ, r=2.4, hollow=True)
    c.segment(f(95, F.at(95)), f(95, VOLT_E[-1] + 0.0009), color=REST, width=1.4)
    c.text(f(95, 0.1715), "13 mV", pos="right", gap=4, color=REST)
    c.text(f(21, 0.2345), "used for the line", pos="right", gap=2, color=READ)
    c.text(f(68, 0.181), "read later", pos="left", gap=2, color=READ)
