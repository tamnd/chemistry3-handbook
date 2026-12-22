"""F4, Chapter 4, fig:cpx-green-violet. The violet and the green ion [CoCl2(NH3)4]+: cis and trans."""

from _f4_complex import brackets, octahedron, page, tint
from _f4_tags import STRUT

from chb.figlib import FULL, figure

COLOURS = "real"
FORMS = ((3.45, ("Cl", "NH3", "NH3", "Cl", "NH3", "NH3"), "violet", "#6D28D9"),
         (9.9, ("Cl", "Cl", "NH3", "NH3", "NH3", "NH3"), "green", "#15803D"))


@figure("f4-04-octahedron-cis-trans", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Two octahedra with cobalt in the middle, four ammonia and two chlorines, each in brackets with the charge plus. Left, "
            "the violet salt: one chlorine is at the top and the other in front on the right, so they are neighbours. Right, the "
            "green salt: one chlorine is at the top and the other at the bottom, with cobalt between them.")
def octahedron_cis_trans(c):
    page(c, FULL, 2.3)
    for x, ligands, words, hue in FORMS:
        c.rounded_rect(x - 2.75, 0.95, x + 2.75, 5.75, 0.12, fill=tint(hue, 0.9), color=tint(hue, 0.6), width=0.8)
        octahedron(c, x, 3.35, "Co", ligands, s=1.62, r=0.42, m=0.38)
        brackets(c, x, 3.35, "+", w=2.1, h=2.15)
        c.text((x, 0.45), STRUT + words, color=hue)
