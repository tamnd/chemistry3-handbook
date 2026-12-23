"""S14, Chapter 6, fig:shp-problem-three-wrong-names. Three cards with a formula, a name and a reason, all wrong."""

from _s14 import page
from _s14_06 import flat

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("s14-06-problem-three-wrong-names", size=(FULL, 2.05), kind="structure",
        alt="Three cards. A, phosphorus trichloride with a Lewis structure with one lone pair at P: tetrahedron, because P has four groups. B, "
            "methanal with a double bond: tetrahedron, because C has four lines, so four groups. C, sulfur dioxide with a lone pair at S: straight, "
            "because it has the same pattern as carbon dioxide.")
def cards(c):
    page(c, FULL, 2.05)
    text = (("A", "PCl_3", "tetrahedron", ("P has four groups.",)), ("B", "H_2CO", "tetrahedron", ("C has four lines,", "so four groups.")),
            ("C", "SO_2", "straight", ("It has the same", "pattern as $\\mathrm{CO_2}$.")))
    for k, (name, tex, shape_, why) in enumerate(text):
        x = 0.1 + 4.46 * k
        c.rounded_rect(x, 0.1, x + 4.3, 5.05, 0.12, fill=tint("#E0A33A", 0.93), color="muted", width=0.9)
        c.text((x + 0.35, 4.7), rf"\textbf{{{name}}}")
        c.label((x + 2.15, 4.7), rf"\mathrm{{{tex}}}", pos="center")
        c.text((x + 2.15, 1.65), f"shape: {shape_}", size="small")
        for i, line in enumerate(why):
            c.text((x + 2.15, 1.1 - 0.42 * i), ("because " + line if i == 0 and len(line) < 0 else line), size="footnotesize", color="mutedtext")
        c.segment((x + 0.3, 1.38), (x + 4.0, 1.38), color="muted", width=0.5)
    flat(c, (2.25, 3.2), [("P", 0, 0), ("Cl", -1, 0), ("Cl", 1, 0), ("Cl", 0, -1)], [(0, k, 1) for k in (1, 2, 3)], [(0, 90)], bond=0.95, gap=0.26)
    flat(c, (6.71, 3.0), [("C", 0, 0), ("O", 0, 1), ("H", -0.87, -0.5), ("H", 0.87, -0.5)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)], [(1, 30), (1, 150)], bond=0.95)
    flat(c, (11.17, 3.1), [("S", 0, 0), ("O", -1, 0), ("O", 1, 0)], [(0, 1, 2), (0, 2, 2)], [(0, 90), (1, 120), (1, 240), (2, 60), (2, -60)], bond=1.05)
