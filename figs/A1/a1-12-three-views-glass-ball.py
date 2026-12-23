"""A1, Chapter 12, fig:elc-ball-views. The ball of glass as you see it, as the protons make it, and as the line says it."""

from _a1_12 import PLUS, RIGHT, SEA, STRUT, beaker, ion, page, panel, probe, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

OUT, IN = (0, 1, 2, 4, 5, 6, 8, 9), (1, 4, 8)         # the taken places of ten, outside and inside


@figure("a1-12-three-views-glass-ball", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three views. What you see: a glass stick with a wet ball in a liquid. What the protons do: a wall of glass with ten places on each side; outside eight are taken, inside three. What the "
            "symbols say: a line that falls with the pH, E equals S times pH zero minus pH.")
def views(c):
    page(c, FULL, 2.6)
    y0, y1 = 0.72, 5.85
    for a, b, head, foot in ((0.1, 3.7, "What you see", "a wet ball of glass"), (3.9, 9.2, "What the protons do", "they sit on places in the skin"), (9.4, 13.36, "What the symbols say", "a voltage for each pH")):
        panel(c, a, y0, b, y1)
        c.text(((a + b) / 2, 6.22), STRUT + head)
        c.text(((a + b) / 2, 0.35), STRUT + foot, color="mutedtext")
    beaker(c, 1.9, 1.2, 2.5, 3.3, 0.72)
    probe(c, 1.9, 5.5, 1.75, 0.26)
    c.polygon([(3.93, 0.75), (5.75, 0.75), (5.75, 5.82), (3.93, 5.82)], fill=tint(SEA, 0.88), color=None, layer=0)
    c.polygon([(7.35, 0.75), (9.17, 0.75), (9.17, 5.82), (7.35, 5.82)], fill=tint(RIGHT, 0.86), color=None, layer=0)
    c.polygon([(5.75, 0.75), (7.35, 0.75), (7.35, 5.82), (5.75, 5.82)], fill="#E2E8F0", color="ink", width=0.9, layer=0)
    for k in range(10):
        y = 1.0 + 0.44 * k
        for x, taken in ((5.93, OUT), (7.17, IN)):
            if k in taken:
                ion(c, x, y, 1, 0.17)
            else:
                c.circle((x, y), 0.12, n=20, fill="white", color="#64748B", width=0.7)
    for x, y in ((4.3, 1.5), (4.9, 2.6), (4.35, 3.6), (5.2, 4.3), (5.3, 1.35), (4.6, 4.75)):
        ion(c, x, y, 1, 0.17)
    for x, y in ((8.1, 2.0), (8.7, 4.1)):
        ion(c, x, y, 1, 0.17)
    c.text((4.85, 5.48), STRUT + "outside", size="footnotesize")
    c.text((6.55, 5.48), STRUT + "glass", size="footnotesize")
    c.text((8.25, 5.48), STRUT + "inside", size="footnotesize")
    f = ph.Frame(c, (0, 14), (-420, 420), box=(9.95, 1.85, 13.05, 4.75))
    c.path([f(0, -420), f(0, 420)], color="ink", width=1.0, arrow="->")
    c.path([f(0, 0), f(14, 0)], color="ink", width=1.0, arrow="->")
    c.path([f(0.4, 59.16 * 6.6), f(13.6, -59.16 * 6.6)], color=PLUS, width=1.8)
    c.text(f(0, 420) + (0.25, 0.2), "$E$", pos="right", gap=0)
    c.text(f(14, 0) + (-0.1, 0.28), "pH", pos="left", gap=0)
    c.text((11.38, 1.25), r"$E = S\,(\mathrm{pH}_0 - \mathrm{pH})$")
