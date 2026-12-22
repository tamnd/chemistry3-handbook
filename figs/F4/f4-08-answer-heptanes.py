"""F4, Chapter 8, fig:chn-answer-heptanes. All nine heptanes, sorted by the length of the parent chain."""

from _f4_chain import CHAIN, COUNT, along, best_chain, dots, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

ROWS = ((7, (molecules.structure("structures/heptane.yaml"),)),
        (6, (molecules.structure("structures/2-methylhexane.yaml"), molecules.structure("structures/3-methylhexane.yaml"))),
        (5, (molecules.structure("structures/2-2-dimethylpentane.yaml"), molecules.structure("structures/2-3-dimethylpentane.yaml"),
             molecules.structure("structures/2-4-dimethylpentane.yaml"), molecules.structure("structures/3-3-dimethylpentane.yaml"),
             molecules.structure("structures/3-ethylpentane.yaml"))),
        (4, (molecules.structure("structures/2-2-3-trimethylbutane.yaml"),)))
ALL = [m for _, row in ROWS for m in row]
assert len({name_of(m) for m in ALL}) == 9 and {m.formula for m in ALL} == {"C7H16"}
SPOTS = ((7, 2.2, 6.35), (6, 6.8, 6.35), (6, 11.3, 6.35), (5, 2.2, 3.75), (5, 6.8, 3.75), (5, 11.3, 3.75), (5, 2.2, 1.15), (5, 6.8, 1.15), (4, 11.3, 1.15))


@figure("f4-08-answer-heptanes", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="The nine heptanes with their names. Chain of seven: heptane. Chain of six: 2-methylhexane, 3-methylhexane. Chain of five: 2,2-, 2,3-, "
            "2,4- and 3,3-dimethylpentane and 3-ethylpentane. Chain of four: 2,2,3-trimethylbutane. 2,3-Dimethylpentane has a mark: it was missing.")
def answer_heptanes(c):
    page(c, FULL, 3.0)
    for mol, (long, x, y) in zip(ALL, SPOTS, strict=True):
        chain, name = best_chain(mol), name_of(mol)
        assert len(chain) == long
        d = skeleton(c, along(mol), (x, y + 0.2), bond=0.58)
        dots(c, d, chain, CHAIN)
        new = name == "2,3-dimethylpentane"
        c.text((x, y - 0.8), rf"\strut {name}" + (", the missing one" if new else ""), color=COUNT if new else "ink")
