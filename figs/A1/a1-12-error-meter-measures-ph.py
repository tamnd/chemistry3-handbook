"""A1, Chapter 12, fig:elc-measures. The meter as a box that knows, and as a box with four stations."""

from _a1_12 import ANALYTE, RIGHT, STRUT, WRONG, beaker, bottle, box, ion, meter, page, probe

from chb.figlib import FULL, figure


@figure("a1-12-error-meter-measures-ph", size=(FULL, 2.8), aspect="auto", kind="map",
        alt="Left: a stick in a glass goes into a dark box with a window that says pH 5.40, and nothing else. Right: the same way with four stations, an ion, a voltage of 91.0 mV, a line and the number 5.40. "
            "Two bottles with 4.01 and 6.86 stand outside, and an arrow goes from them to the line.")
def measures(c):
    page(c, FULL, 2.8)
    c.text((2.0, 6.6), STRUT + "the box knows it", color=WRONG)
    c.text((9.0, 6.6), STRUT + "the box computes it", color=RIGHT)
    c.segment((4.25, 0.4), (4.25, 6.6), color="light", width=1.0)
    c.rounded_rect(0.7, 3.7, 3.3, 5.9, 0.15, color="ink", width=1.2, fill="#1F2937")
    c.rounded_rect(1.05, 4.5, 2.95, 5.5, 0.06, color=None, fill="white")
    c.text((2.0, 5.0), STRUT + "pH 5.40")
    beaker(c, 2.0, 0.9, 1.9, 1.8, 0.7, "#D9B300")
    probe(c, 2.0, 3.0, 1.2, 0.14)
    c.segment((2.0, 3.0), (2.0, 3.7), color="ink", width=1.4)
    xs, w, low, top = (4.6, 6.85, 9.1, 11.35), 1.95, 3.2, 5.3
    for k, (x, head) in enumerate(zip(xs, ("an ion", "a voltage", "a line", "a number"), strict=True)):
        box(c, x, low, x + w, top, RIGHT if k == 2 else "ink")
        c.text((x + w / 2, 5.7), STRUT + head)
        if k:
            c.arrow((x - 0.27, 4.25), (x - 0.03, 4.25), color="ink", width=1.4)
    beaker(c, 5.57, 3.4, 1.2, 1.5, 0.75, "#D9B300")
    for x, y in ((5.3, 3.75), (5.8, 3.95), (5.45, 4.25)):
        ion(c, x, y, 1, 0.14)
    c.text((7.82, 4.25), "91.0 mV")
    c.path([(9.4, 5.0), (9.4, 3.5), (10.85, 3.5)], color="ink", width=1.0)
    c.path([(9.55, 4.95), (10.7, 3.6)], color=RIGHT, width=1.8)
    c.path([(9.4, 4.25), (10.147, 4.25), (10.147, 3.5)], color=ANALYTE, width=1.1, dash="dashed")
    meter(c, 12.32, 4.25, "5.40", 1.6, 0.85)
    bottle(c, 9.5, 0.75, "4.01", 0.95, 1.4)
    bottle(c, 10.65, 0.75, "6.86", 0.95, 1.4)
    c.arrow((10.07, 2.3), (10.07, 3.12), color=RIGHT, width=1.5)
    c.text((8.85, 1.45), STRUT + "two bottles and a person", pos="left", gap=0, color=RIGHT)
