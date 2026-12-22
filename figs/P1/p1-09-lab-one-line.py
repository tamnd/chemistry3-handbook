"""P1, Chapter 9, fig:bon-lab-one-line. Substances whose higher electronegativity is that of chlorine stand on one line."""

from _p1_09 import CHI, MARK, in_triangle, tint

from chb.figlib import FULL, figure

M = CHI["Cl"]
HIGH = 0.62
CASES = (("Cl", "\\mathrm{Cl}_2"), ("C", "\\mathrm{CCl}_4"), ("Na", "\\mathrm{NaCl}"))
for s, _ in CASES:
    mean, diff = in_triangle(s, "Cl")
    assert abs(diff - 2 * (M - mean)) < 1e-12


@figure("p1-09-lab-one-line", size=(FULL, 2.6), kind="map",
        alt="The triangle of the map, empty except for one straight line. It starts on the base at 2.98, the value of "
            "chlorine, and goes up to the left. On it stand chlorine, CCl4 and NaCl. A small step shows that the line goes up "
            "by 1 when the mean goes down by one half. Right of the line the higher value is larger, left of it smaller.")
def lab_one_line(c):
    c.aspect = "auto"
    lo, hi = CHI["Cs"], CHI["F"]
    c.view(0.25, 4.3, -0.5 * HIGH, 3.4 * HIGH)

    def at(mean, diff):
        return mean, HIGH * diff
    c.polygon([at(lo, 0), at(M, 0), at((lo + M) / 2, M - lo)], fill=tint(MARK, 0.9), color="none", width=0)
    c.polygon([at(lo, 0), at(hi, 0), at((lo + hi) / 2, hi - lo)], fill="none", color="muted", width=1.0)
    for x in (1, 2, 3):
        c.segment((x, 0), (x, -0.05 * HIGH), width=0.7)
        c.label((x, -0.05 * HIGH), str(x), pos="below")
    c.segment((0.55, 0), (0.55, 3 * HIGH), width=0.7)
    for y in (0, 1, 2, 3):
        c.segment((0.55, y * HIGH), (0.5, y * HIGH), width=0.7)
        c.label((0.5, y * HIGH), str(y), pos="left")
    c.label((0.55, 3.13 * HIGH), "\\Delta\\chi", pos="above")
    c.path([at(M, 0), at((lo + M) / 2, M - lo)], color=MARK, width=1.6)
    for s, name in CASES:
        c.point(at(*in_triangle(s, "Cl")), r=2.6, color=MARK)
        c.label(at(*in_triangle(s, "Cl")), name, pos="above right", gap=4)
    p, q, r = at(2.5, 2 * (M - 2.5)), at(2.0, 2 * (M - 2.5)), at(2.0, 2 * (M - 2.0))
    c.path([p, q, r], color="ink", width=0.9, dash="dashed")
    c.text(((p[0] + q[0]) / 2, p[1]), "0.5 back", pos="below", gap=3)
    c.text((q[0], (q[1] + r[1]) / 2), "1 up", pos="left", gap=3)
    c.label(at((lo + M) / 2, M - lo), "m=2.98", pos="left", color=MARK, gap=6)
    c.text(at(1.85, 0.35), "higher value below m", color=MARK)
    c.text((3.62, 1.55 * HIGH), "higher value above m", pos="right", gap=0)
    c.arrow((3.6, 1.55 * HIGH), at(3.0, 1.0), color="muted", width=0.8)
    c.text((2.27, -0.44 * HIGH), "mean electronegativity")
