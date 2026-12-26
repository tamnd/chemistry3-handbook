"""P5, Chapter 7, fig:ram-thermometer. The ratio of the two sides against the temperature for three steps."""

from _p5 import SHAKE, STRUT, page, says
from _p5_07 import GREEN, sides

from chb.figlib import figure


@figure("p5-07-thermometer-curve", size=(5.3, 3.0), kind="graph",
        alt="Three curves of the ratio gain over loss against the temperature from 100 to 1000 K. For a step of 100 the curve is high and nearly level above 400 K. For 460 it rises steadily from nearly 0 to 0.6. For 1388 it stays near zero up to 400 K.")
def curves(c):
    page(c, 5.3, 3.0)
    fx, fy = lambda t: 1.6 + (t - 100) / 900 * 9.2, lambda r: 1.3 + 5.3 * r
    c.segment((fx(100), fy(0)), (fx(1000), fy(0)), width=0.8)
    c.segment((fx(100), fy(0)), (fx(100), fy(1.05)), width=0.8)
    for t in range(100, 1001, 100):
        c.segment((fx(t), fy(0)), (fx(t), fy(0) - 0.1), width=0.8)
        if t % 200 == 0:
            c.text((fx(t), fy(0) - 0.12), STRUT + str(t), pos="below", size="small", gap=0)
    for r in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        c.segment((fx(100), fy(r)), (fx(100) - 0.1, fy(r)), width=0.8)
        c.text((fx(100) - 0.14, fy(r)), STRUT + f"{r:.1f}", pos="left", size="small", gap=0)
    c.text((6.2, 0.75), STRUT + "temperature in K", pos="below", size="small", gap=0)
    c.text((1.75, 7.0), STRUT + "gain side over loss side", pos="right", size="small", gap=0)
    c.segment((fx(298), fy(0)), (fx(298), fy(0.95)), color="light", width=0.9, dash="dashed")
    c.text((fx(298) + 0.08, fy(0.93)), STRUT + "298 K", pos="right", size="small", color="mutedtext", gap=0)
    for step, dash in ((100, "solid"), (460, "dashed"), (1388, "dotted")):
        c.path([(fx(t), fy(sides(GREEN, step, t))) for t in range(100, 1001, 10)], color=SHAKE, width=1.8, dash=dash)
        c.circle((fx(298), fy(sides(GREEN, step, 298))), 0.07, color="ink", fill="ink", width=0.4)
        c.text((fx(1000) + 0.1, fy(sides(GREEN, step, 1000))), STRUT + f"{step} cm$^{{-1}}$", pos="right", gap=0)
    says(c, 13.2, 0.3, "computed for 532 nm")
