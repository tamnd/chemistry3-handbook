"""Q2, Chapter 11, fig:chg-better-clouds. Nine sets for water with B3LYP: the dipole moment of the cloud against the charge of oxygen by halves."""

from _q2_11 import BACK, FULL, GREY, MEASURED, MU, RULE_HUE, SMALL, graph, halves, page, triangle, words

from chb.figlib import figure


@figure("q2-11-better-cloud-other-charge", size=(FULL, 3.4), kind="graph",
        alt="Nine triangles over the dipole moment from 1.5 to 2.2 debye. STO-3G stands far left at minus 0.30 and 6-31G* far right at minus 0.77. Three plain sets come "
            "nearer to the measured line at 1.857. Four sets stand within 0.02 of this line, and their charges are minus 0.17, minus 0.36, minus 0.59 and plus 0.62.")
def fig(c):
    page(c, FULL, 3.4)
    hue = RULE_HUE["Mulliken"]
    p = {s: halves(s) for s in ("STO-3G", "6-31G*", "cc-pVDZ", "cc-pVTZ", "cc-pVQZ", "aug-cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ", "Sadlej_pVTZ")}
    near = [s for s, (d, _) in p.items() if abs(d - 1.857) < 0.02]
    assert near == ["aug-cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ", "Sadlej_pVTZ"] and [p[s][1] for s in near] == [-0.167, -0.355, -0.588, 0.623]
    f = graph(c, (1.5, 1.25, 12.9, 8.0), (1.5, 2.2), (-1.0, 0.8), [1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2], [-0.8, -0.4, 0, 0.4, 0.8], "dipole moment of the cloud / D",
              "charge of oxygen, $e$")
    c.segment(f(1.5, 0), f(2.2, 0), color=GREY, width=0.6, layer=BACK)
    c.segment(f(MU["water"], -1.0), f(MU["water"], 0.8), color=MEASURED, width=1.3, layer=BACK)
    words(c, f(MU["water"], 0)[0] - 0.12, f(0, -0.9)[1], "measured", pos="left", gap=0, color=MEASURED)
    for a, b in (("cc-pVDZ", "cc-pVTZ"), ("cc-pVTZ", "cc-pVQZ"), ("aug-cc-pVDZ", "aug-cc-pVTZ"), ("aug-cc-pVTZ", "aug-cc-pVQZ")):
        c.segment(f(*p[a]), f(*p[b]), color=hue, width=0.9, dash="solid" if "aug" in a else "dashed")
    for s, (d, q) in p.items():
        x, y = f(d, q)
        triangle(c, (x, y), color=hue)
        left = s in ("aug-cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ")
        words(c, x + (-0.25 if left else 0.25), y - (0.3 if s == "cc-pVQZ" else 0), s.replace("_", " "), pos="left" if left else "right", gap=0, size=SMALL)
