"""A2, Chapter 7, fig:shi-check-ring. Vanillin with a letter at each kind of hydrogen."""

from _a2_07 import FULL, PROTON, draw, figure, letters_at, page, tag

WHERE = ((6, "a"), (9, "b"), (8, "c"), (4, "d"), (1, "e"), (11, "f"))


@figure("a2-07-check-ring", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="The formula of vanillin: a ring with CHO at one end, OH at the other end and an OCH3 beside the OH. Letters a to f stand at the "
            "CHO, at the three hydrogens of the ring, at the OCH3 and at the OH.")
def check_ring(c):
    page(c, FULL, 1.95)
    d = draw(c, "vanillin", 6.73, 2.5, 1.0)
    letters_at(c, d, "vanillin", [(n, word, PROTON) for n, word in WHERE[:-1]])
    x, y = d.atom(WHERE[-1][0])
    tag(c, x - 0.85, y, WHERE[-1][1])

