"""F4, Chapter 9, fig:grp-answer-cream. The four molecules of the hand cream."""

from _f4_groups import has, marked, page
from _f4_tags import STRUT

from chb.figlib import FULL, figure, molecules

CREAM = (
    (has(molecules.structure("structures/propane-1-2-diol.yaml"), "alcohol", "alcohol"), (2.2, 5.6), "propane-1,2-diol"),
    (has(molecules.structure("structures/octyl-ethanoate.yaml"), "ester"), (8.8, 5.6), "octyl ethanoate"),
    (has(molecules.structure("structures/hexadecan-1-ol.yaml"), "alcohol"), (4.7, 2.2), "hexadecan-1-ol"),
    (has(molecules.structure("structures/methylparaben.yaml"), "ester", "alcohol"), (11.1, 2.35), "methyl 4-hydroxybenzoate"),
)


@figure("f4-09-answer-label-cream", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Four skeletons with bands under their groups. Propane-1,2-diol: three carbons with two OH. Octyl ethanoate: a "
            "chain of eight on the O of an ester. Hexadecan-1-ol: a chain of sixteen with OH at its end. Methyl "
            "4-hydroxybenzoate: a ring with OH and, straight across, an ester with one carbon on the O.")
def answer_label_cream(c):
    page(c, FULL, 2.9)
    for mol, (x, y), name in CREAM:
        marked(c, mol, (x, y), 0.6, r=0.2)
        c.text((x, y - 1.75), STRUT + name)
