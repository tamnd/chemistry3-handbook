"""A2, Chapter 8, fig:cpl-three-ring. Three signals of a ring with three groups at 500 MHz, solved with all states."""

from _a2_08 import FULL, GREY, STRUT, drawn, figure, page, solved

HZ = 0.17
SHIFTS = (7.80, 7.45, 6.95)


@figure("a2-08-problem-three-on-a-ring", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="Three signals with a scale bar of 10 Hz. At 7.80 ppm two lines stand close together. At 7.45 ppm there are two such pairs. At 6.95 ppm two single lines stand as far apart as the two pairs.")
def three(c):
    page(c, FULL, 2.1)
    lines = solved([500 * s for s in SHIFTS], {(0, 1): 2, (1, 2): 8})
    for k, s in enumerate(SHIFTS):
        x = 2.2 + 4.5 * k
        c.segment((x - 2.0, 0.95), (x + 2.0, 0.95), color="ink", width=0.7)
        drawn(c, lambda f, x=x, s=s: x - (f - 500 * s) * HZ, 0.95, 3.2, lines, 500 * s - 11, 500 * s + 11, 0.7, 0.62)
        c.text((x, 0.45), STRUT + f"{s:.2f} ppm")
    c.arrow((0.3, 4.75), (0.3 + 10 * HZ, 4.75), color=GREY, both=True, width=0.9)
    c.text((0.45 + 10 * HZ, 4.75), STRUT + "10 Hz", color=GREY, pos="right", gap=0)
