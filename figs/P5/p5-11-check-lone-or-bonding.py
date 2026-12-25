"""P5, Chapter 11, fig:pes-check-lone. Three invented bands with their steps."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import share

from chb.figlib import FULL, figure

BANDS = ((0.06, 0.25), (1.6, 0.19), (1.1, 0.29))


@figure("p5-11-check-lone-or-bonding", size=(FULL, 2.1), kind="spectrum",
        alt="Three invented bands side by side. Band 1 has one tall line and a small one, step 0.25 electronvolts. Band 2 is a row of six lines, step 0.19. "
            "Band 3 is a row of five lines, step 0.29.")
def bands(c):
    page(c, FULL, 2.1)
    for k, (mean, step) in enumerate(BANDS):
        x0, s = 0.5 + 4.55 * k, [share(mean, v) for v in range(6)]
        c.segment((x0 - 0.3, 0.95), (x0 + 3.75, 0.95), width=1.0)
        for v, h in enumerate(s):
            if h > 0.012:
                c.segment((x0 + 0.2 + 2.4 * step * v, 0.95), (x0 + 0.2 + 2.4 * step * v, 0.95 + 2.3 * h / max(s)), color=LOST, width=2.2)
        a, b = x0 + 0.2, x0 + 0.2 + 2.4 * step
        c.segment((a, 0.75), (b, 0.75), width=0.9)
        for q in (a, b):
            c.segment((q, 0.65), (q, 0.85), width=0.9)
        c.text((x0 + 0.2, 0.35), STRUT + f"step {step:.2f} eV", pos="right", gap=0)
        c.text((x0 + 1.7, 3.85), STRUT + f"band {k + 1}")
    c.text((0.2, 4.95), STRUT + "first step of each molecule: 0.25 eV", pos="right", gap=0)
    says(c, 13.35, 4.95, "invented")
