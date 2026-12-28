"""M3, Chapter 13. Four sheets of metal on four roofs, with temperature and melting point."""

import math

from _m3 import BACK, LINE, MAIN, MARK, PULL, page, says, soft, words

from chb.figlib import FULL, figure


@figure("m3-13-check-lead-on-a-roof", size=(FULL, 2.9), kind="drawing",
        alt="Four small roofs with a sheet of metal on each. Copper on a hot roof at 60 degrees Celsius, copper melts at 1358 "
            "kelvin. Lead in the snow at minus 5 degrees, lead melts at 601 kelvin. Aluminium on a hot roof at 60 degrees, it melts "
            "at 933 kelvin. Zinc on a hot roof at 60 degrees, it melts at 693 kelvin.")
def views(c):
    page(c, FULL, 2.9)
    for k, (n, s, m, colour, snow) in enumerate((("copper", "60 °C", 1358, "#B45309", 0), ("lead", "−5 °C", 601, "#4B5563", 1), ("aluminium", "60 °C", 933, "#9CA3AF", 0), ("zinc", "60 °C", 693, "#64748B", 0))):
        x = 1.75 + 3.32 * k
        c.path([(x - 1.2, 2.6), (x - 1.2, 3.7), (x, 4.9), (x + 1.2, 3.7), (x + 1.2, 2.6)], closed=True, color=LINE, width=1.1, fill="#F3F4F6", layer=BACK)
        c.path([(x + 0.02, 5.0), (x + 1.45, 3.57), (x + 1.45, 3.35), (x + 0.02, 4.78)], closed=True, color=LINE, width=1.0, fill=colour, layer=MAIN)
        c.path([(x - 0.02, 5.0), (x - 1.45, 3.57), (x - 1.45, 3.35), (x - 0.02, 4.78)], closed=True, color=LINE, width=1.0, fill="#E5E7EB", layer=MAIN)
        if snow:
            c.path(soft([(x - 1.5, 3.62), (x - 0.7, 4.55), (x, 5.25), (x + 0.7, 4.55), (x + 1.5, 3.62), (x + 0.75, 4.32), (x, 5.02), (x - 0.75, 4.32)], closed=True), closed=True, color="#94A3B8", width=0.9, fill="#ffffff", layer=MARK)
            for u, v in ((-1.1, 5.6), (-0.4, 6.1), (0.3, 5.75), (0.95, 6.15), (1.15, 5.2)):
                for a in (0, 60, 120):
                    p = (0.13 * math.cos(math.radians(a)), 0.13 * math.sin(math.radians(a)))
                    c.segment((x + u - p[0], v - p[1] - 0.1), (x + u + p[0], v + p[1] - 0.1), color=PULL, width=1.0)
        else:
            c.circle((x + 0.95, 5.65), 0.27, fill="#FBBF24", color="#B45309", width=1.0)
            for a in range(0, 360, 45):
                q = (math.cos(math.radians(a)), math.sin(math.radians(a)))
                c.segment((x + 0.95 + 0.36 * q[0], 5.65 + 0.36 * q[1]), (x + 0.95 + 0.52 * q[0], 5.65 + 0.52 * q[1]), color="#B45309", width=1.1)
        words(c, x, 3.2, s)
        words(c, x, 1.75, [rf"\textbf{{{n}}}", rf"melts at {m} K"])
    says(c, 13.2, 0.35, "invented roofs, measured melting points")
