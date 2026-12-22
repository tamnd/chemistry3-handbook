"""F3, Chapter 11, fig:man-data-choice. Three decisions about one row of the chocolate trial."""

from _f3_11 import CHOICES, IN, KNOWN, OUT, row

from chb.figlib import FULL, figure


@figure("f3-11-data-choice", size=(FULL, 1.7), kind="graph",
        alt="Three bars on an axis from 0.055 to 0.085. Without D019 the bar goes from 0.065 to 0.076, with all 21 from 0.058 to 0.080, and without the "
            "zero from 0.064 to 0.076. The medians of all three lie at 0.070. A green line marks 0.0734.")
def data_choice(c):
    def x(v):
        return 1.6 + 4.0 * (v - 0.055) / 0.03
    c.segment((x(0.0734), 0), (x(0.0734), 1.4), color=KNOWN, width=1.0)
    c.text((x(0.0734), 1.4), "certified", pos="above", color=KNOWN)
    c.segment((x(0.055), 0), (x(0.085), 0), width=0.6)
    for t in (0.055, 0.06, 0.065, 0.07, 0.075, 0.08, 0.085):
        c.tick((x(t), 0))
        c.label((x(t), 0), f"{t:.3f}", pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(0.07), -0.44), "cadmium, mg in 1 kg", pos="center")
    for y, (name, t) in zip((1.12, 0.72, 0.32), CHOICES.items(), strict=True):
        _, _, both, m, mid = (v * 1e-4 for v in row(t))
        color = OUT if name == "all 21" else IN
        c.segment((x(m - both), y), (x(m + both), y), color=color, width=1.8)
        for e in (-both, both):
            c.segment((x(m + e), y - 0.08), (x(m + e), y + 0.08), color=color, width=1.2)
        c.point((x(m), y), color=color, r=3)
        c.segment((x(mid), y - 0.13), (x(mid), y + 0.13), width=1.4)
        c.text((x(0.055), y), name, pos="left", gap=6, color=color)
