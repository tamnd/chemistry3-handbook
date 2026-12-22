"""F4, Chapter 9, fig:grp-ten-words. The ten words of the data lab in three boxes."""

from dataclasses import replace

from _f4_groups import KINDS, MINUS, MARK, ending, marked, page
from _f4_tags import STRUT, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import BACK

WORDS = (
    (molecules.structure("structures/tocopheryl-acetate.yaml"), (3.4, 7.95), "tocopheryl acetate", "acetate", "ester", 0.33, 0.9),
    (molecules.structure("structures/hexadecan-1-ol.yaml"), (10.1, 7.95), "cetyl alcohol", "alcohol", "alcohol", 0.38, 0.9),
    (molecules.structure("structures/2-phenoxyethan-1-ol.yaml"), (2.7, 5.6), "phenoxyethanol", "ol", "alcohol", 0.46, 1.42),
    (molecules.structure("structures/avobenzone.yaml"), (7.6, 5.6), "avobenzone", "one", "ketone", 0.46, 1.42),
    (molecules.structure("structures/citric-acid.yaml"), (11.8, 5.6), "citric acid", "acid", "acid", 0.46, 1.42),
    (molecules.structure("structures/glycerol.yaml"), (1.7, 1.7), "glycerin", "in", "", 0.48, 1.3),
    (molecules.structure("structures/vanillin.yaml"), (3.95, 1.7), "vanillin", "in", "", 0.48, 1.3),
    (molecules.structure("structures/bht.yaml"), (6.35, 1.7), "BHT", "", "", 0.48, 1.3),
    (molecules.structure("structures/methylparaben.yaml"), (8.9, 1.7), "methylparaben", "", "", 0.48, 1.3),
    (molecules.structure("structures/eucalyptol.yaml"), (12.0, 1.7), "eucalyptol", "ol", "", 0.55, 1.3),
)

def flat(mol):
    """Tocopheryl acetate on its side: the rings of the record turned by a quarter, and the chain (atoms 13 to 28) drawn straight."""
    xy = [(b, -a) for a, b in mol.xy]
    x, y = xy[8]
    xy[11] = (x + 0.35, y + 0.95)
    step = 0
    for n in range(12, 28):
        if n in (16, 21, 26):                       # the methyl groups stand on the atom before them
            xy[n] = (xy[n - 1][0], xy[n - 1][1] + 1)
            continue
        step += 1
        xy[n] = (x + 0.866 * step, y - 0.5 * (step % 2))
    return replace(mol, xy=tuple(xy))


BOXES = (((0.1, 3.8, 13.36, 9.1), r"\textbf{true}: the last letters name a group that is there", MARK),
         ((0.1, 0.08, 10.35, 3.6), r"\textbf{silent}: the word says nothing about a group", "#475569"),
         ((10.55, 0.08, 13.36, 3.6), r"\textbf{false}: no OH", MINUS))


@figure("f4-09-ten-words", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Three boxes. In the box with the title true stand five skeletons: tocopheryl acetate, cetyl alcohol, "
            "phenoxyethanol, avobenzone and citric acid. In the box silent stand glycerin, vanillin, BHT and methylparaben. "
            "In the box false stands eucalyptol. Coloured bands mark the groups. In the box true the letters of each word "
            "that name the group are in the same colour as its band.")
def ten_words(c):
    page(c, FULL, 3.6)
    for (x0, y0, x1, y1), title, colour in BOXES:
        c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=0.9, fill=tint(colour, 0.95), layer=BACK)
        c.text((x0 + 0.15, y1 - 0.28), STRUT + title, pos="right", gap=0, color=colour, size="footnotesize")
    for mol, (x, y), name, tail, kind, bond, low in WORDS:
        marked(c, flat(mol) if name.startswith("toco") else mol, (x, y), bond, r=0.15, kinds=[k for k in KINDS if k != "double"])
        if kind:
            ending(c, (x, y - low), name, tail, kind)
        else:
            c.text((x, y - low), STRUT + name)
