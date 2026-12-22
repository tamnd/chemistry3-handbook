"""F4, Chapter 8, fig:chn-boiling. The boiling points of the five hexanes at one atmosphere, from Table 2m of Rossini 1947."""

from _f4_chain import CHAIN, along, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

FIVE = ((molecules.structure("structures/hexane.yaml"), 68.742), (molecules.structure("structures/3-methylpentane.yaml"), 63.284),
        (molecules.structure("structures/2-methylpentane.yaml"), 60.274), (molecules.structure("structures/2-3-dimethylbutane.yaml"), 57.990),
        (molecules.structure("structures/2-2-dimethylbutane.yaml"), 49.743))
BRANCHES = [sum(len(m.neighbours(n)) - 2 for n in range(1, 7) if len(m.neighbours(n)) > 2) for m, _ in FIVE]
assert BRANCHES == [0, 1, 1, 2, 2] and [t for _, t in FIVE] == sorted((t for _, t in FIVE), reverse=True)


@figure("f4-08-boiling-of-hexanes", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A scale from 45 to 70 degrees Celsius with five points. 2,2-dimethylbutane boils at 49.7, 2,3-dimethylbutane at 58.0, 2-methylpentane at 60.3, "
            "3-methylpentane at 63.3 and hexane at 68.7. The three rows are for no, one and two branches, and the points move to the left from row to row.")
def boiling_of_hexanes(c):
    page(c, FULL, 2.7)
    x = lambda t: 2.6 + 0.4 * (t - 45)       # noqa: E731
    for k in range(3):
        y = 5.7 - 1.95 * k
        c.text((0.2, y), rf"\strut {('no branch', 'one branch', 'two branches')[k]}", pos="right", gap=0, color="mutedtext")
        c.segment((2.6, y - 0.75), (12.8, y - 0.75), color="muted", width=0.5)
    for (mol, t), b in zip(FIVE, BRANCHES, strict=True):
        y = 5.7 - 1.95 * b
        c.circle((x(t), y - 0.75), 0.12, n=30, fill=CHAIN, color="white", width=0.8)
        skeleton(c, along(mol), (x(t), y + 0.38), bond=0.36)
        c.text((x(t), y - 0.42), rf"\strut {t:.1f}", color=CHAIN)
        assert name_of(mol)
    c.segment((2.6, 0.75), (12.8, 0.75), width=0.9)
    for t in range(45, 71, 5):
        c.segment((x(t), 0.75), (x(t), 0.65), width=0.9)
        c.label((x(t), 0.42), str(t), pos="center", tick=True)
    c.text((13.35, 0.42), r"\strut °C", pos="left", gap=0, color="mutedtext")
