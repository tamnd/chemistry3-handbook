"""F3, Chapter 13, fig:con-limits-that-fail. How far each distance to the Sun is from the fixed length, in half widths of its limits."""

import math

from _f3_13 import DOUBT, HOLDS, OFF, READ, SUN, tint

from chb.figlib import BACK, FULL, figure

assert [f"{abs(z):.0f}" for z, (n, *_) in zip(OFF, SUN, strict=True) if n in ("Millstone Hill", "Soviets")] == ["82", "48"]


@figure("f3-13-limits-that-fail", size=(FULL, 3.35), kind="graph",
        alt="Fifteen bars, one for each distance to the Sun, on a scale where each step is ten times the one before. A bar shorter than 1 means "
            "that the limits hold the fixed length. Only the bars of Brower, 1950, with 0.7, and of the California Institute of Technology, 1961, "
            "with 0.2, are so short. Most have 2 to 10. Three have 15, 48 and 82.")
def limits_that_fail(c):
    x0, u, top = 7.2, 2.35, 7.35                                            # x0 is 1; one step of u is a factor of ten
    left = x0 - u
    c.polygon([(left, 0), (x0, 0), (x0, top), (left, top)], fill=tint("#475569", 0.86), color="none", width=0, layer=BACK)
    for t, word in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
        c.path([(x0 + u * t, 0), (x0 + u * t, top)], color="light", width=0.4, layer=BACK)
        c.label((x0 + u * t, 0), word, pos="below", size="footnotesize", tick=True)
    for i, ((name, year, *_), z, ok) in enumerate(zip(SUN, OFF, HOLDS, strict=True)):
        y = 7.05 - 0.485 * i
        colour, end = DOUBT if ok else READ, x0 + u * math.log10(abs(z))
        c.text((0, y), f"{year}", pos="right", gap=0)
        c.text((1.15, y), {"S. T. L.": "S.T.L.", "Cal. Tech.": "Cal. Tech."}.get(name, name), pos="right", gap=0)
        c.polygon([(left, y - 0.15), (end, y - 0.15), (end, y + 0.15), (left, y + 0.15)], fill=tint(colour, 0.35), color=colour, width=0.7)
        c.text((end + 0.12, y), f"{abs(z):.1f}" if abs(z) < 9.95 else f"{abs(z):.0f}", pos="right", gap=0)
    c.segment((left, 0), (x0 + 2.05 * u, 0), width=0.8)
    c.text((left + 0.5 * u, top + 0.25), "limits hold", pos="center")
    c.text((x0 + u, top + 0.25), "limits fail", pos="center")
    c.text((x0 + 0.5 * u, -0.85), "distance from the length of today, in half widths of the limits", pos="center")
