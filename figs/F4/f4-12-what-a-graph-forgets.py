"""F4, Chapter 12, fig:smi-forgets. Three things that are not in the list of atoms and bonds."""

from _f4_12 import MARK, molecules, page, skeleton
from _f4_skel import sticks

from chb.figlib import FULL, figure
from chb.molecule import read

BUTANE = molecules.structure("structures/butane.yaml")
ALANINE = molecules.structure("structures/alanine-l.yaml")
WATER = molecules.structure("structures/water.yaml")


def mirrored(mol):
    """The mirror image: the line with the other mark, and the same places on the page."""
    out = read(mol.smiles.replace("@", "@@"))
    out.xy = mol.xy
    return out


@figure("f4-12-what-a-graph-forgets", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three panels. First, a model of water with the question how long and how wide: sizes. Second, the skeleton of butane "
            "stretched, and butane folded back at its middle bond: turns. Third, two wedge drawings of alanine that are mirror images: "
            "the hand. A line under the third says that this one makes two substances.")
def what_a_graph_forgets(c):
    page(c, FULL, 2.0)
    for x, w in ((0.05, 3.7), (4.0, 4.2), (8.45, 4.95)):
        c.rounded_rect(x, 0.95, x + w, 5.0, 0.15, color="muted", width=0.7)
    sticks(c, WATER, (1.9, 2.75), scale=1.0)
    c.text((1.9, 4.6), r"\strut how long, how wide?")
    skeleton(c, BUTANE, (6.1, 3.9), bond=0.75)
    c.path([(5.45, 2.35), (5.78, 1.65), (6.42, 1.65), (6.75, 2.35)], color="ink", width=0.8)
    c.arrow((6.1, 3.35), (6.1, 2.35), color=MARK, width=1.4)
    skeleton(c, ALANINE, (9.68, 3.0), bond=0.62)
    skeleton(c, mirrored(ALANINE), (12.2, 3.0), bond=0.62)
    c.segment((10.95, 1.5), (10.95, 4.6), color=MARK, width=1.0, dash="dashed")
    for x, words in ((1.9, "lengths and angles"), (6.1, "turns about a bond"), (10.93, "the hand: two substances")):
        c.text((x, 0.42), rf"\strut {words}", color=MARK if "hand" in words else "ink")
