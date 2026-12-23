"""O1, Chapter 2, fig:drw-frame-and-groups. Atenolol twice: all lines equal, and the groups in colour on a grey frame."""

from _o1_02 import KINDS, STRUT, groups, has, light, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.5
DRUG = has(record("atenolol"), "amide", "alcohol", "amine", "ether")


@figure("o1-02-frame-and-groups", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeleton of atenolol two times. Above, all lines look the same. Below, bands of colour lie under four places: "
            "amine, alcohol, ether and amide. All the rest is a flat ring and short pieces of chain.")
def frame_and_groups(c):
    page(c, FULL, H)
    skeleton(c, DRUG, (6.73, 5.0), bond=0.78)
    d = light(c, skeleton(c, DRUG, (6.73, 2.0), bond=0.78))
    for kind, atoms in groups(DRUG):
        x, _y = sum(d.atom(n) for n in atoms) / len(atoms)
        low = d.box[1] - 0.35
        c.text((x, low), STRUT + KINDS[kind].name, color=KINDS[kind].colour)
    c.segment((0.3, 3.62), (13.16, 3.62), color="light", width=0.6)
