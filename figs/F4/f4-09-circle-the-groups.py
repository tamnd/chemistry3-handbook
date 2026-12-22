"""F4, Chapter 9, fig:grp-circle. The groups of aspirin, marked rightly and wrongly. The moving figure is
interactive/group-finder."""

from _f4_groups import KINDS, MARK, MINUS, cross, has, hook, marked, page, ring, skeleton

from chb.figlib import FULL, figure, molecules

MOL = has(molecules.structure("structures/aspirin.yaml"), "acid", "ester")
ESTER, ACID = (2, 3, 4), (11, 12, 13)


@figure("f4-09-circle-the-groups", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="The skeleton of aspirin twice. On the left, with a tick, one line goes round C, O and O of the acid and one line goes round C, O and "
            "O of the ester. On the right, with a cross, the same atoms have four lines: ketone and alcohol where the acid is, and "
            "ketone and ether where the ester is.")
def circle_the_groups(c):
    page(c, FULL, 2.35)
    d = marked(c, MOL, (3.2, 3.45), bond=0.88, r=0.24)
    for atoms, kind in ((ACID, "acid"), (ESTER, "ester")):
        ring(c, d, atoms, KINDS[kind].colour, r=0.42)
    note(c, d, 13, "acid", KINDS["acid"].colour)
    note(c, d, 3, "ester", KINDS["ester"].colour)
    hook(c, 1.35, 0.55, colour=MARK)
    c.text((3.4, 0.55), r"\strut two groups, no atom twice", color=MARK)
    d = skeleton(c, MOL, (10.0, 3.45), 0.88)
    for atoms, words in (((11, 12), "ketone?"), ((13,), "alcohol?"), ((2, 3), "ketone?"), ((4,), "ether?")):
        ring(c, d, atoms, MINUS, r=0.42 if atoms == (13,) else 0.33, dash="dashed", width=1.0)
        note(c, d, atoms[-1], words, MINUS)
    cross(c, 7.9, 0.55, colour=MINUS)
    c.text((10.35, 0.55), r"\strut four groups that are not there", color=MINUS)


SIDE = {12: (0.95, -0.25), 13: (-0.1, -0.78), 3: (0.0, 0.62), 4: (0.35, -0.55)}


def note(c, d, n, words, colour):
    p = d.atom(n)
    c.text((p[0] + SIDE[n][0], p[1] + SIDE[n][1]), rf"\strut {words}", color=colour)
