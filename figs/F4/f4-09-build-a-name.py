"""F4, Chapter 9, fig:grp-build. The name 4-hydroxypent-2-enoic acid in five frames."""

from _f4_chain import numbers
from _f4_groups import COUNT, GREY, KINDS, MARK, bent, glow, groups, has, page, skeleton
from _f4_tags import STRUT

from chb.figlib import FULL, figure, molecules

# atoms: 1 CH3, 2 the C with OH, 3 its O, 4 and 5 the C=C, 6 the C of the acid, 7 its O, 8 the O of its OH
MOL = has(molecules.structure("structures/4-hydroxypent-2-enoic-acid.yaml"), "acid", "alcohol", "double")
CHAIN = [6, 5, 4, 2, 1]
assert MOL.formula == "C5H8O3"
FRAMES = (("who wins?", "-oic acid"), ("the chain", "pent + -oic acid"), ("the numbers", "1 at the acid"),
          ("the rest", "4-hydroxypent-2-enoic acid"), ("the test", r"$\mathrm{C_5H_8O_3}$"))


@figure("f4-09-build-a-name", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Five frames with the same skeleton of 4-hydroxypent-2-enoic acid. In frame 1 the acid group is marked: oic acid. "
            "In frame 2 the chain of five carbons is marked: pent, oic acid. In frame 3 the carbons have the numbers 1 to 5 "
            "from the acid. In frame 4 the double bond at 2 and the OH at 4 are marked, and the name is complete. In frame 5 "
            "the atoms are counted: C5H8O3.")
def build_a_name(c):
    page(c, FULL, 3.3)
    acid = next(atoms for kind, atoms in groups(MOL) if kind == "acid")
    double = next(atoms for kind, atoms in groups(MOL) if kind == "double")
    alcohol = next(atoms for kind, atoms in groups(MOL) if kind == "alcohol")
    for k, (head, name) in enumerate(FRAMES):
        x, y = 2.3 + 4.43 * (k % 3) + 2.2 * (k // 3), 6.35 - 4.15 * (k // 3)
        c.rounded_rect(x - 2.1, y - 2.05, x + 2.1, y + 1.85, 0.1, color="muted", width=0.7)
        c.text((x, y + 1.5), STRUT + rf"\textbf{{{k + 1}}}\quad {head}", size="footnotesize", color="mutedtext")
        d = skeleton(c, MOL, (x, y + 0.1), 0.66)
        if k == 1:
            glow(c, d, CHAIN, MARK, 0.19, 0.8)
        if k in (0, 2, 3):
            glow(c, d, acid, KINDS["acid"].colour, 0.19)
        if k == 3:
            glow(c, d, double, COUNT, 0.19)
            glow(c, d, alcohol, KINDS["alcohol"].colour, 0.19)
        if k in (2, 3):
            numbers(c, d, CHAIN, GREY, gap=0.29)
        c.text((x, y - 1.65), STRUT + name)
