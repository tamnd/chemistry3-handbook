"""I2, Chapter 5, fig:hue-group. Cobalt, rhodium and iridium with six ammonia: the gap grows out of the visible light."""

from _i2_05 import AIMS, digits, formula, light, page
from _i2_numbers import GAP, nanometres
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-down-the-group", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Three lines from zero on an axis of the gap up to 42,000 per centimetre. Cobalt with six ammonia: 22,900, inside the visible light. Rhodium: 34,000 and iridium: 41,000, both in the "
            "ultraviolet, to the right of the rainbow.")
def down_the_group(c):
    page(c, FULL, 2.1)
    x = lambda v: 2.7 + 9.3 * v / 42000
    a, b = 1e7 / 700, 25000
    for k in range(60):
        u, v = a + k * (b - a) / 60, a + (k + 1) * (b - a) / 60
        c.polygon([(x(u), 1.2), (x(v) + 0.01, 1.2), (x(v) + 0.01, 1.6), (x(u), 1.6)], fill=light(2e7 / (u + v)), color=None, width=0)
    c.text((x(33500), 1.4), r"\strut ultraviolet", gap=0, color="muted")
    c.segment((x(0), 1.15), (x(42000), 1.15), width=1.0)
    for v in range(0, 42001, 7000):
        c.segment((x(v), 1.15), (x(v), 1.03), width=0.9)
        c.text((x(v), 0.75), r"\strut " + digits(v), gap=0)
    c.text((x(21000), 0.28), r"\strut gap in cm$^{-1}$", gap=0, color="muted")
    for k, metal in enumerate(("Co", "Rh", "Ir")):
        y, gap = 4.6 - 0.95 * k, GAP[f"[{metal}(NH3)6]3+"][0]
        c.text((2.5, y), r"\strut " + formula(rf"[{metal}(NH_3)_6]^{{3+}}"), pos="left", gap=0)
        c.segment((x(0), y), (x(gap), y), color=AIMS, width=5.0)
        c.text((x(gap) + 0.12 if metal == "Co" else x(gap) - 0.1, y + (0 if metal == "Co" else 0.36)), rf"\strut {digits(gap)}, {round(nanometres(gap))} nm",
               pos="right" if metal == "Co" else "left", gap=0)
