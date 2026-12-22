"""F2, Chapter 11, fig:air-agreement. What the agreement of July 2012 asks of the chemistry laboratories, Appendix A, parts II and IV."""

from _f2_11 import table

from chb.figlib import FULL, figure

ROWS = [("a written procedure", ("Whoever does the work signs it. If the batch grows, it is", "looked at again.")), ("training", ("Everybody is trained, the head of the group too. The", "record of it is kept for five years.")),
        ("a second person", ("Nobody works alone with a liquid that catches fire by", "itself in air.")), ("clothes", ("A flame-resistant coat, and under it no synthetic cloth.", "The person who works does not pay for the coat.")),
        ("somebody who looks", ("Up to three visits a year by the state, and none is", "announced."))]


@figure("f2-11-what-the-agreement-asks", size=(FULL, 2.6), kind="graph",
        alt="A table with five rows. A written procedure: whoever does the work signs it, and if the batch grows, it is looked at again. Training: everybody is trained, the head of the group too, and the record of it is kept for five years. "
            "A second person: nobody works alone with a liquid that catches fire by itself in air. Clothes: a flame-resistant coat, and under it no synthetic cloth; the person who works does not pay for the coat. Somebody who looks: up to "
            "three visits a year by the state, and none is announced.")
def asks(c):
    c.view(0, 13.4, 0, 6.57)
    table(c, (0.25, 4.2), ("what", "what the agreement says"), ROWS, 13.4, 6.52, step=1.12)
