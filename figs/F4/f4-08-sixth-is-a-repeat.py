"""F4, Chapter 8, fig:chn-sixth. Two finds that look new, and the names that show them to be old."""

from _f4_chain import bent, longest, name_of, numbers, page, skeleton
from _f4_tags import COUNT, MARK

from chb.figlib import FULL, figure, molecules

ONE = bent(molecules.structure("structures/3-methylpentane.yaml"), 150, 90, 150, 30, -30)
TWO = bent(molecules.structure("structures/2-methylpentane.yaml"), -30, 30, -90, -30, -90)
FINDS = ((ONE, "3-methylpentane", "is it 2-ethylbutane?"), (TWO, "2-methylpentane", "is it 2-propylpropane?"))
for mol, name, _ in FINDS:
    assert name_of(mol) == name


@figure("f4-08-sixth-is-a-repeat", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two skeletons with six carbons. Under the first stands the question: is it 2-ethylbutane? The band shows a chain of five, so it is 3-methylpentane. "
            "Under the second stands: is it 2-propylpropane? The band shows a chain of five, so it is 2-methylpentane.")
def sixth_is_a_repeat(c):
    page(c, FULL, 2.3)
    for (mol, name, ask), x in zip(FINDS, (3.5, 10.0), strict=True):
        way = min((w for one in longest(mol) for w in (one, one[::-1])), key=lambda w: [k for k, a in enumerate(w, 1) for m in mol.neighbours(a) if m not in w])
        d = skeleton(c, mol, (x, 3.6), bond=0.85, highlight=way)
        numbers(c, d, way, gap=0.42)
        c.text((x, 1.1), rf"\strut {ask}", color=COUNT)
        c.text((x, 0.5), rf"\strut No: {name}, already on the list.", color=MARK)
