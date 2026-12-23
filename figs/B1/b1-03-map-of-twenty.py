"""B1, Chapter 3, fig:ami-map. The twenty amino acids by the volume of the part in a chain and by the scale of Kyte and Doolittle."""

from _b1 import GROUPS, badge, key, page
from _b1_03 import ORDER, SCALE, VOLUME, graph
from _b1_numbers import GROUP

from chb.figlib import FULL, figure

PLACE = {"Asp": "left", "Asn": "below", "Glu": "above", "Gln": "below", "Val": "left", "Cys": "left", "Ala": "left", "Trp": "left"}


@figure("b1-03-map-of-twenty", size=(FULL, 3.55), kind="graph",
        alt="A map of the twenty amino acids. To the right the volume grows from 48 cubic angstroms for glycine to 163 for tryptophan. Upwards is "
            "the scale of Kyte and Doolittle from minus 4.5 for arginine to plus 4.5 for isoleucine. The oily ones with a drop are in the upper "
            "half and in the middle, the polar ones with a dot are in the middle and below, and the four charged ones are at the lower edge.")
def draw(c):
    page(c, FULL, 3.55)
    at = graph(c, 1.3, 1.35, 11.6, 6.1, (40, 172), (-5, 5), range(40, 172, 20), (-4, -2, 0, 2, 4), r"volume of the part in a chain in Å$^3$",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    c.text((1.3, 7.75), "leaves water most easily", pos="right", color="mutedtext", gap=0)
    c.text(at(41, -4.6), "water holds it best", pos="right", color="mutedtext", gap=2)
    assert len(ORDER) == 20
    for n in ORDER:
        x, y = at(VOLUME[n], SCALE[n])
        badge(c, GROUP[n], x, y, 0.17)
        way = PLACE.get(n, "right")
        d = {"right": (0.17, 0), "left": (-0.17, 0), "above": (0, 0.17), "below": (0, -0.17)}[way]
        c.text((x + d[0], y + d[1]), n, pos=way, color=GROUPS[GROUP[n]], gap=2)
    key(c, 5.6, 8.6, step=1.95)
