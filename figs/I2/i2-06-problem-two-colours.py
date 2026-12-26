"""I2, Chapter 6, fig:spn-problem-colours. The bands of one solid of iron(II) in its two forms, above the colours of the light."""

import math

from _i2_04 import light
from _i2_06 import AIMS, BETWEEN, page, say
from chb.figlib import FULL, figure


@figure("i2-06-problem-two-colours", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="An axis of wavenumber from 10,000 to 30,000 per centimetre with a strip of the colours of visible light between 14,300 and 25,000. Form P has one weak band at 12,000, outside the strip. Form Q has bands at 18,000 and 26,000.")
def problem_two_colours(c):
    page(c, FULL, 2.1)
    x = lambda v: 2.2 + (v - 10000) * 5.2e-4
    for k in range(110):
        a, b = (14300 + 97.3 * j for j in (k, k + 1))
        c.polygon([(x(a), 0.95), (x(b) + 0.01, 0.95), (x(b) + 0.01, 1.3), (x(a), 1.3)], fill=light(2e7 / (a + b)), color=None, width=0)
    c.segment((x(10000), 0.95), (x(30000), 0.95), width=1.2)
    for v in range(10000, 30001, 5000):
        c.segment((x(v), 0.95), (x(v), 0.8), width=1.0)
        say(c, x(v), 0.45, f"{v:,}", small=True)
    say(c, 1.4, 0.45, "cm⁻¹", small=True, hue="muted")
    for y, letter, hue, bands in ((3.45, "P", AIMS, ((12000, 0.55),)), (1.75, "Q", BETWEEN, ((18000, 1.1), (26000, 1.1)))):
        say(c, 0.5, y + 0.4, letter, bold=True)
        c.path([(x(v), y + sum(t * math.exp(-(((v - m) / 1300) ** 2)) for m, t in bands)) for v in range(10000, 30001, 50)], color=hue, width=1.5)
        for m, t in bands:
            say(c, x(m) + 0.85, y + 0.75 * t, f"{m:,}", pos="right", small=True)
