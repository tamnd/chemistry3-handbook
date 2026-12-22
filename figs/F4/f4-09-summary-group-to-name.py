"""F4, Chapter 9, fig:grp-summary. From each group to its ending and to its prefix."""

from _f4_groups import KINDS, ORDER, ending, marked, page
from _f4_tags import STRUT, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import BACK

ROWS = (
    ("acid", molecules.structure("structures/butanoic-acid.yaml"), "butanoic acid", "oic acid", "carboxy-",
     None, ""),
    ("ester", molecules.structure("structures/ethyl-acetate.yaml"), "ethyl ethanoate", "oate", "acetyloxy-",
     molecules.structure("structures/aspirin.yaml"), "aspirin"),
    ("amide", molecules.structure("structures/butanamide.yaml"), "butanamide", "amide", "acetamido-",
     None, ""),
    ("nitrile", molecules.structure("structures/butanenitrile.yaml"), "butanenitrile", "nitrile", "cyano-",
     None, ""),
    ("aldehyde", molecules.structure("structures/butanal.yaml"), "butanal", "al", "oxo-",
     None, ""),
    ("ketone", molecules.structure("structures/butan-2-one.yaml"), "butan-2-one", "one", "oxo-",
     molecules.structure("structures/4-oxopentanoic-acid.yaml"), "4-oxopentanoic acid"),
    ("alcohol", molecules.structure("structures/butan-1-ol.yaml"), "butan-1-ol", "ol", "hydroxy-",
     molecules.structure("structures/lactic-acid.yaml"), "lactic acid"),
    ("amine", molecules.structure("structures/butan-1-amine.yaml"), "butan-1-amine", "amine", "amino-",
     molecules.structure("structures/glycine.yaml"), "glycine"),
)


@figure("f4-09-summary-group-to-name", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="A table with eight rows: acid, ester, amide, nitrile, aldehyde, ketone, alcohol and amine. In the middle a "
            "skeleton with the group as the winner and its name: butanoic acid, ethyl ethanoate, butanamide, butanenitrile, "
            "butanal, butan-2-one, butan-1-ol, butan-1-amine. On the right the prefix of the group when it loses, with a "
            "skeleton and a name for four of them: aspirin, 4-oxopentanoic acid, lactic acid and glycine.")
def summary_group_to_name(c):
    page(c, FULL, 3.6)
    for x, words in ((1.0, "group"), (4.2, "it wins: the ending"), (9.6, "it loses: the prefix")):
        c.text((x, 8.87), rf"\strut \textbf{{{words}}}", size="footnotesize", color="mutedtext")
    for k, (kind, mol, name, tail, front, other, long) in enumerate(ROWS):
        y = 8.08 - 1.07 * k
        colour = KINDS[kind].colour
        assert kind == ORDER[k]
        c.rounded_rect(0.05, y - 0.5, 13.41, y + 0.5, 0.08, color=None, fill=tint(colour, 0.93), layer=BACK)
        c.text((1.0, y), rf"\strut \textbf{{{KINDS[kind].name}}}", color=colour)
        marked(c, mol, (2.95, y), 0.42, r=0.15)
        ending(c, (5.3, y), name, tail, kind)
        c.text((7.55, y), STRUT + front, color=colour)
        if other:
            marked(c, other, (9.12, y), 0.32, kinds=(kind,), r=0.13)
            c.text((10.08, y), STRUT + long, size="scriptsize", pos="right", gap=0)
