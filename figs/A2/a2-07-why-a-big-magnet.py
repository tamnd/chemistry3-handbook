"""A2, Chapter 7, fig:shi-why-a-big-magnet. Three signals of linoleic acid at 60 and at 500 MHz, computed."""

from _a2_07 import AXIS, FULL, STRUT, WIDE, Signal, figure, page, proton

THREE = (Signal(2.77, 2, ((7.0, 2),)), Signal(2.35, 2, ((7.5, 2),)), Signal(2.05, 4, ((7.0, 3),)))


@figure("a2-07-why-a-big-magnet", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two computed spectra from 3.0 to 1.8 ppm. At 60 MHz the three signals at 2.77, 2.35 and 2.05 ppm are broad combs that nearly "
            "touch each other. At 500 MHz the same signals are three narrow groups with wide empty room between them.")
def big_magnet(c):
    page(c, FULL, 3.0)
    ticks = (3.0, 2.8, 2.6, 2.4, 2.2, 2.0, 1.8)
    for mhz, y0 in ((60, 4.6), (500, 1.1)):
        s = proton(c, (0.4, WIDE - 0.4, y0, y0 + 2.7), THREE, mhz, 3.0, 1.8, ticks, axis=AXIS if mhz == 500 else "", width=1.5, top=0.72, mark=False)
        for q in THREE:
            s.name(q.shift, 0.8, f"{q.shift:.2f}")
        c.text((0.4, y0 + 2.6), STRUT + f"{mhz} MHz", pos="right", gap=0)
