"""S13, Chapter 7, fig:roo-problem-judge-boxes. Three box drawings of oxygen by three students: one right, one that costs more energy,
and one that no atom ever has."""

from _s13 import page
from _s13_07 import room

from chb.figlib import FULL, boxes, figure

ROWS = (("A", ("ud", "ud", "")), ("B", ("ud", "u", "u")), ("C", ("uu", "u", "u")))
CONFIG = {"1s": 2, "2s": 2, "2p": 4}


def rules(cells):
    return boxes.broken(CONFIG, {"1s": ["ud"], "2s": ["ud"], "2p": list(cells)})


assert [rules(cells) for _, cells in ROWS] == [["hund"], [], ["pauli"]]


@figure("s13-07-problem-judge-boxes", size=(FULL, 1.15), kind="orbital",
        alt="Three drawings of the boxes 1s, 2s and 2p, each with eight arrows. In all of them 1s and 2s have one arrow up and one down. In 2p, drawing A has "
            "two full boxes and an empty one. Drawing B has one full box and two boxes with one arrow up. Drawing C has two arrows up in the first box "
            "and one arrow up in each of the others.")
def judge(c):
    page(c, FULL, 1.15)
    side = 0.56
    for k, (name, cells) in enumerate(ROWS):
        x, y = 0.75 + 4.55 * k, 1.15
        c.text((x - 0.2, y + side / 2), rf"\textbf{{{name}}}", pos="left", gap=2)
        for sub, held in (("1s", ("ud",)), ("2s", ("ud",)), ("2p", cells)):
            for i, arrows in enumerate(held):
                room(c, x + i * side, y, arrows, side, sub[1])
            c.label((x + len(held) * side / 2, y), rf"{sub[0]}\mathrm{{{sub[1]}}}", pos="below", gap=3)
            x += len(held) * side + 0.24
