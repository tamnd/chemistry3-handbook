"""B3, Chapter 8, fig:cdn-turn. The transfer RNA of the entry 1EHZ from the front and from the side. The moving figure is interactive/turn-transfer-rna."""

from _b3 import page
from _b3_01 import words
from _b3_07_space import ball, paint, turned
from _b3_08 import PATH, bead
from _b3_08_trna import flat, tube
from chb.figlib import FULL, figure


@figure("b3-08-turn-transfer-rna", size=(FULL, 3.1), aspect="auto", kind="molecule-3d",
        alt="The same band twice. From the front it is a wide L with the word below and the amino acid at the upper right. From the side, after a quarter turn, it is a narrow upright form, about as thick as one double helix.")
def turn_trna(c):
    page(c, FULL, 3.1)
    s, y = 0.093, 4.3
    for x, turn, t in ((3.4, 0, "from the front"), (9.6, 90, "after a quarter turn")):
        def at(p, turn=turn):
            return turned(flat(p), turn, 0)
        def put(q, x=x):
            return x + s * q[0], y + s * q[1]
        chain = [at(PATH[n, "P"]) for n in range(1, 77)]
        tube(c, chain, x, y, s)
        ring = [at(PATH[n, "ring"]) for n in (34, 35, 36)]
        for n, q in zip((34, 35, 36), ring, strict=True):
            c.segment(put(chain[n - 1]), put(q), color="#BE123C", width=1.6)
        paint(c, [ball(q, 0.18, "#BE123C", "white") for q in ring], x, y, s)
        b = put(at(PATH[76, "O3'"]))
        bead(c, b[0] + (0.25 if turn == 0 else 0), b[1] + 0.15, "F", r=0.32)
        words(c, x - 2.4, 7.4, t, "right")
    c.segment((11.9, 0.7), (11.9 + 20 * s * 0.5, 0.7), width=1.2)
    words(c, 11.9 + 5 * s, 1.0, "1 nm")
