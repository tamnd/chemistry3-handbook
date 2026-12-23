"""O1, Chapter 9, fig:eli-find. 2-Bromobutane with the hydrogen atoms that can leave, and the alkenes that they give."""

from _o1_09 import CENTRE, GO, OUT, arrow, mark, page, put_sk, words

from chb.figlib import FULL, figure


@figure("o1-09-find-the-hydrogens", size=(FULL, 2.2), kind="structure",
        alt="2-Bromobutane in letters: CH3, CH2, CH with Br, CH3. The carbon atom with bromine is marked. The three hydrogen atoms of the methyl group beside it and "
            "the two of the CH2 group are marked and drawn as atoms. The methyl group at the far end is grey with the words: no part in this. Arrows "
            "lead to but-1-ene on the left and to the E and the Z form of but-2-ene on the right.")
def find(c):
    page(c, FULL, 2.2)
    y = 4.0
    xs = (4.6, 5.9, 7.2, 8.6)
    for a, b in zip(xs, xs[1:]):
        c.segment((a + 0.2, y), (b - (0.2 if b < 8 else 0.3), y), color="ink", width=1.1)
    mark(c, (xs[1], y), CENTRE, 0.33)
    for x, t, colour in zip(xs, (r"\mathrm{C}", r"\mathrm{C}", r"\mathrm{C}", r"\mathrm{CH_3}"), ("ink", CENTRE, "ink", "mutedtext"), strict=True):
        c.label((x, y), t, pos="center", color=colour)
    for x, places in ((xs[0], ((-0.72, 0), (0, 0.72), (0, -0.72))), (xs[2], ((0, 0.72), (0, -0.72)))):
        for dx, dy in places:
            c.segment((x + 0.28 * dx, y + 0.28 * dy), (x + 0.7 * dx, y + 0.7 * dy), color=GO, width=1.2)
            mark(c, (x + dx, y + dy), GO, 0.22)
            c.label((x + dx, y + dy), r"\mathrm{H}", pos="center", color=GO)
    x = xs[1]
    c.segment((x, y + 0.2), (x, y + 0.6), color="ink", width=1.1)
    c.label((x, y + 0.82), r"\mathrm{Br}", pos="center", color=OUT)
    c.segment((x, y - 0.2), (x, y - 0.55), color="ink", width=1.1)
    c.label((x, y - 0.75), r"\mathrm{H}", pos="center")
    words(c, 8.4, y + 0.55, "no part in this", "mutedtext", "right")
    words(c, 3.6, y, "3 H", GO, "left")
    words(c, xs[2] + 0.35, y - 0.72, "2 H", GO, "right")
    arrow(c, (3.9, 2.9), (2.9, 1.95), GO)
    arrow(c, (7.6, 2.75), (8.5, 1.95), GO)
    put_sk(c, "but-1-ene", 1.1, 1.25)
    words(c, 2.1, 0.35, "but-1-ene")
    put_sk(c, "2e-but-2-ene", 6.9, 1.25)
    words(c, 7.9, 0.35, "$E$")
    put_sk(c, "2z-but-2-ene", 9.9, 1.25)
    words(c, 10.9, 0.35, "$Z$")
    words(c, 11.5, 0.9, "but-2-ene", "ink", "right")
