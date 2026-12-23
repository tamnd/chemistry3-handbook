"""O1, Chapter 7, fig:hil-early-and-late. A halogen atom takes a hydrogen atom from methane: the model of two parabolas with an own height of
30 kJ/mol, and under each pass the hydrogen atom at the place that the model gives."""

from _o1_07 import HIGH, HILL, LOW, crossing, page, tint, two_curves

from _o1 import CENTRE
from chb.figlib import FULL, figure

CH, HCL, HBR, OWN = 439, 432, 366, 30                       # kJ/mol; the last one is chosen
ROWS = (("Cl", CH - HCL, LOW), ("Br", CH - HBR, HIGH))
assert [d for _, d, _ in ROWS] == [7, 73]
assert [f"{crossing(d, OWN)[0]:.2f}" for _, d, _ in ROWS] == ["0.53", "0.80"]


@figure("o1-07-early-and-late", size=(FULL, 3.4), kind="energy-profile",
        alt="Two profiles. With a chlorine atom the end lies 7 kilojoule per mole above the start, and the pass is in the middle. With a bromine atom the end lies 73 above "
            "the start and the pass is close to it. Under each one the hydrogen atom stands between carbon and the halogen: in the middle for chlorine, near bromine for bromine.")
def two(c):
    page(c, FULL, 3.4)
    for n, (name, d, ink) in enumerate(ROWS):
        x0, wide, y0, k = 0.7 + 6.9 * n, 5.2, 2.35, 0.052
        c.arrow((x0 - 0.45, y0 - 0.35), (x0 - 0.45, 7.9), color="ink", width=0.6)
        c.arrow((x0 - 0.45, y0 - 0.35), (x0 + wide + 0.45, y0 - 0.35), color="ink", width=0.6)
        c.text((x0 - 0.35, 8.1), "energy", pos="right", gap=0)
        pts = [(x0 + wide * i / 100, y0 + k * two_curves(d, OWN, i / 100)) for i in range(101)]
        c.path(pts, color=HILL, width=1.7)
        place, high = crossing(d, OWN)
        top = (x0 + wide * place, y0 + k * high)
        c.segment(top, (top[0], 1.55), color=ink, width=0.7, dash="dashed")
        c.circle(top, 0.1, color=ink, fill=tint(ink, 0.3), width=0.9)
        c.text(top, "pass", pos="above", gap=5, color=ink)
        end = y0 + k * d
        c.segment((x0, y0), (x0 + wide + 0.35, y0), color="muted", width=0.5, dash="dashed")
        c.arrow((x0 + wide + 0.2, y0), (x0 + wide + 0.2, end), color="ink", width=0.9)
        if d > 20:
            c.text((x0 + wide + 0.15, (y0 + end) / 2), f"{d}", pos="left", gap=3)
        else:
            c.text((x0 + wide - 0.2, end), f"{d} kJ/mol", pos="above", gap=5)
        c.label((x0 + 0.2, 7.1), rf"\mathrm{{CH_4 + {name}^{{\bullet}}}}", pos="right", gap=0, color=ink)
        y, a, b = 0.95, x0 + 0.1, x0 + wide - 0.1                  # carbon, hydrogen and the halogen under the pass
        h = a + 0.95 + (b - a - 1.9) * place
        c.segment((a, y), (h, y), color="ink", width=1.4, dash="dotted")
        c.segment((h, y), (b, y), color=ink, width=1.4, dash="dotted")
        for p, r, t, col in ((a, 0.48, r"\mathrm{CH_3}", CENTRE), (h, 0.27, r"\mathrm{H}", "#6B7280"), (b, 0.42, rf"\mathrm{{{name}}}", ink)):
            c.circle((p, y), r, color=col, fill=tint(col, 0.85), width=0.9)
            c.label((p, y), t, pos="center")
    c.text((6.75, 0.15), "where the hydrogen atom is on the pass", pos="center", color="mutedtext")
