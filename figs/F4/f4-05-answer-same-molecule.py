"""F4, Chapter 5, fig:ske-answer-same. The eight skeletons in four groups, with the longest chain of each in colour."""

from _f4_skel_eight import WAYS, draw, page

from chb.figlib import FULL, figure


@figure("f4-05-answer-same-molecule", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="The eight skeletons in four groups, each with its longest chain in colour. A and D: a chain of six, hexane. B, F and H: a chain of "
            "five with a branch at its second carbon, 2-methylpentane. C and G: a chain of five with a branch in the middle, 3-methylpentane. "
            "E: a chain of four with two branches, 2,3-dimethylbutane.")
def answer_same_molecule(c):
    page(c, FULL, 2.6)
    place = {"A": (1.95, 5.6), "D": (5.2, 5.6), "C": (8.6, 5.5), "G": (11.8, 5.5),
             "B": (1.75, 1.9), "F": (4.6, 1.9), "H": (7.1, 1.9), "E": (11.2, 1.9)}
    for name, signs in WAYS.items():
        size = {draw(c, s, place[s], chain=True) for s in signs}
        assert len(size) == 1
        x = sum(place[s][0] for s in signs) / len(signs)
        y = place[signs[0]][1] - 1.6
        c.text((x, y), rf"\strut {' and '.join(signs) if len(signs) < 3 else 'B, F and H'}: {name}")
