"""O3, Chapter 2: strain beside the hill."""

from _o3_02 import hill, HILLS
from _o3_02_draw import FULL, page, axes, POINT, words, figure


@figure("o3-02-strain-beside-the-hill", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Seven rings as points, strain across and the hill for opening upwards, in kilojoules per mole. Cyclobutane 109 "
            "and 262, cyclopropane 115 and 274, bicyclo[3.1.0]hexane 142 and 240, bicyclo[2.1.1]hexane 163 and 230, "
            "bicyclo[2.2.0]hexane 223 and 151, bicyclo[2.1.0]pentane 229 and 191, spiropentane 266 and 232. No line is drawn.")
def strain_beside_the_hill(c):
    page(c, FULL, 2.95)
    at = axes(c, (1.5, 12.9, 1.3, 6.7), (60, 300), (130, 290), [100, 150, 200, 250, 300], [150, 200, 250], "strain, kJ/mol", "hill for the opening, kJ/mol")
    side = {"cyclobutane": "left", "cyclopropane": "right", "bicyclo[3.1.0]hexane": "right", "bicyclo[2.2.0]hexane": "left", "bicyclo[2.1.0]pentane": "right"}
    for n in HILLS:
        s, h = hill(n)
        x, y = at(s, h)
        c.circle((x, y), 0.1, fill=POINT, color=POINT, width=0.6)
        if n in ("spiropentane", "bicyclo[2.1.1]hexane"):
            words(c, x, y + (0.32 if n == "spiropentane" else -0.34), n)
        else:
            words(c, x + (0.22 if side[n] == "right" else -0.22), y, n, pos="right" if side[n] == "right" else "left")
