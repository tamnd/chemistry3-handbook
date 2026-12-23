"""A2, Chapter 8, fig:cpl-check-simple. Three pairs of partners at 500 MHz, for the check."""

from _a2_08 import FULL, GREY, STRUT, drawn, figure, page, solved, tag

HZ = 0.0185
PAIRS = (("A", 7.40, 6.80, 8), ("B", 6.90, 6.84, 8), ("C", 2.65, 2.63, 16))


@figure("a2-08-check-is-it-simple", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="Three rows with computed signals at the same scale. A: 7.40 and 6.80 ppm, step 8 Hz, two separate doublets. B: 6.90 and 6.84 ppm, step 8 Hz, four lines close together. C: 2.65 and "
            "2.63 ppm, step 16 Hz, nearly one line.")
def simple(c):
    page(c, FULL, 2.8)
    for k, (letter, a, b, j) in enumerate(PAIRS):
        y0 = 4.9 - 2.2 * k
        tag(c, 0.45, y0 + 0.75, letter, r=0.3)
        c.text((1.05, y0 + 0.97), STRUT + f"{a:.2f} and {b:.2f} ppm", pos="right", gap=0)
        c.text((1.05, y0 + 0.5), STRUT + f"$J = {j}$ Hz", pos="right", gap=0)
        c.segment((5.6, y0), (13.2, y0), color="ink", width=0.6)
        lines = solved((a * 500, b * 500), {(0, 1): j})
        m = (a + b) * 250
        drawn(c, lambda f, m=m: 9.4 - (f - m) * HZ, y0, 1.7, lines, m - 200, m + 200, 2.0)
    c.arrow((8.5, 6.3), (8.5 + 50 * HZ, 6.3), color=GREY, both=True, width=0.9)
    c.text((8.5 + 50 * HZ + 0.15, 6.3), STRUT + "50 Hz", color=GREY, pos="right", gap=0)
