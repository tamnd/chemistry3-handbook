"""S15, Chapter 10, fig:lit-against-air. Eight gases against air."""

from _s15 import MARK, page
from _s15_10 import AIR, F, HEAVY, LIGHT, MASS, PLAIN, words

from chb.figlib import FULL, figure, tint


@figure("s15-10-against-air", size=(FULL, 2.2), kind="graph",
        alt="Bars for the mass of eight gases against the same volume of air. Hydrogen 0.07, helium 0.14, methane 0.55, ammonia 0.59, nitrogen 0.97, oxygen 1.10, carbon dioxide 1.52, sulfur dioxide 2.21. A line stands at 1 for air.")
def draw(c):
    page(c, FULL, 2.2)
    x0, k, y = 1.6, 4.6, 5.05
    for g in ("H2", "He", "CH4", "NH3", "N2", "O2", "CO2", "SO2"):
        d = MASS[g] / AIR
        c.rounded_rect(x0, y - 0.2, x0 + k * d, y + 0.2, 0.01, width=0.7, fill=tint(LIGHT if d < 0.9 else HEAVY if d > 1.2 else PLAIN, 0.55))
        words(c, x0 - 0.2, y, F[g], pos="left", gap=0)
        words(c, x0 + k * d + (0.12 if not 0.9 < d < 1 else 0.25), y, f"{d:.2f}", pos="right", gap=0)
        y -= 0.56
    c.segment((x0, 0.8), (x0, 5.35), width=0.9)
    c.segment((x0 + k, 0.75), (x0 + k, 5.35), width=1.2, color=MARK, dash="dashed")
    words(c, x0 + k, 0.45, "air = 1", color=MARK)
    words(c, 8.6, 4.2, "rises at first")
    words(c, 9.9, 2.53, "stays about where it is")
    words(c, 11.2, 1.69, "sinks at first")
