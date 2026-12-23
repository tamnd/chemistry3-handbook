"""P3, Chapter 7, fig:pot-misconception-volume-is-kept. The scale before and after, and the marks of the glass."""

from _p3 import page
from _p3_07 import ALCOHOL, MASS_A, MASS_B, MIXED, WATER, cylinder, words

from chb.figlib import FULL, figure

COLOURS = "real"
BLEND = "#6F8FA8"
TOTAL = MASS_A + MASS_B


@figure("p3-07-misconception-volume-is-kept", size=(FULL, 3.1), kind="drawing",
        alt="Two scales. On the first stand 500 mL of water and 500 mL of alcohol in two cylinders, on the second one cylinder with the mixture. "
            "Both displays read 893.8 g without the glass. The mixture stands at 965 mL, under a dashed line at 1000 mL.")
def kept(c):
    page(c, FULL, 3.1)
    h, y = 4.6, 2.05
    for x0, x1 in ((0.7, 6.3), (7.9, 12.3)):
        c.rounded_rect(x0, 0.75, x1, 1.75, 0.12, width=1.1, fill="#E5E7EB")
        c.segment((x0 + 0.15, 1.85), (x1 - 0.15, 1.85), width=2.2)
        m = (x0 + x1) / 2
        c.rounded_rect(m - 0.95, 0.95, m + 0.95, 1.55, 0.05, width=0.7, fill="#F1F7E8")
        words(c, (m, 1.25), f"{TOTAL:.1f} g")
    cylinder(c, 2.1, y, 1.2, h, [(500, WATER)], marks=(500,))
    cylinder(c, 4.7, y, 1.2, h, [(500, ALCOHOL)], marks=(500,))
    top = cylinder(c, 10.1, y, 1.2, h, [(MIXED, BLEND)], marks=(500,))
    full = y + h
    c.segment((9.45, full), (11.1, full), color="muted", width=0.8, dash="dashed")
    c.text((11.1, full), "1000 mL", pos="right", color="mutedtext", gap=2, size="footnotesize")
    c.text((9.45, top - 0.12), f"{MIXED:.0f} mL", pos="left", gap=2)
    words(c, (3.5, 7.45), "before")
    words(c, (10.1, 7.45), "after")
    words(c, (6.75, 0.3), "mass without the glass", color="mutedtext", size="footnotesize")
