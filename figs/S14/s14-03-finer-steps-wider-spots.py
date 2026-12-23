"""S14, Chapter 3, fig:brg-finer-steps-wider-spots. Red light through films with steps of 4000, 2000 and 1000 nm, from above."""

import math

from _s14_03 import RED, STRUT, along, film, page, tint

from chb.figlib import FULL, figure

R = 2.55


@figure("s14-03-finer-steps-wider-spots", size=(FULL, 2.35), kind="graph",
        alt="Three half circles, each with a film at the bottom and red light that comes from below. With steps of 4000 nanometres there are thirteen spots, close together, the first at 9 degrees. With 2000 nanometres there are seven, the first at 18 degrees. With 1000 nanometres there are three, the first at 39 degrees.")
def finer_steps(c):
    page(c, FULL, 2.35)
    for k, step in enumerate((4000, 2000, 1000)):
        x, y = 2.27 + 4.46 * k, 2.15
        c.arc((x, y), R * 0.82, 0, 180, color="muted", width=1.0)
        lines = {4000: 5, 2000: 9, 1000: 17}[step]
        c.segment((x - 0.9, y), (x + 0.9, y), color="light", width=3.0)
        for i in range(lines):
            u = x - 0.8 + 1.6 * i / (lines - 1)
            c.segment((u, y - 0.13), (u, y + 0.13), color="ink", width=1.1 if lines < 17 else 0.8)
        c.segment((x, y - 0.85), (x, y - 0.18), color=RED, width=2.2)
        n = 0
        while film(step, n) is not None:
            for s in (1, -1) if n else (1,):
                p = along((x, y), 90 - s * film(step, n), R * 0.82)
                c.segment(along((x, y), 90 - s * film(step, n), 0.2), p, color=RED if n < 2 else tint(RED, 0.5), width=1.1 if n < 2 else 0.6)
                c.circle(p, 0.1 if n < 2 else 0.07, color=RED, fill=RED if n < 2 else tint(RED, 0.5), width=0.8)
            n += 1
        a = film(step)
        q = along((x, y), 90 - a / 2, R * 0.82 + 0.05)
        c.arc((x, y), 1.2, 90 - a, 90, color="ink", width=1.0)
        c.label(along((x, y), 90 - a, R * 0.82 + 0.05), rf"{a:.0f}°", pos=90 - a, gap=3)
        assert math.isfinite(q[0])
        c.text((x, 0.95), STRUT + f"step {step} nm")
        c.text((x, 0.42), STRUT + f"{1000000 // step} lines in 1 mm", color="mutedtext")
