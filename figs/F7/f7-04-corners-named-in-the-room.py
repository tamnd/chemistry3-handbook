"""F7, Chapter 4, fig:mtb-places. The places and the mirror lines belong to the table, the letters to the card."""

from _f7 import around, mark, page
from _f7_04 import TURN, card, moved

from chb.figlib import FULL, figure


@figure("f7-04-corners-named-in-the-room", size=(FULL, 2.0), kind="drawing",
        alt="Two triangles of card on the same three broken mirror lines with the places 1, 2 and 3. On the left the corners a, b, c lie on the places 1, 2, 3. A blue arrow shows a turn by one third against the clock. On the right the corners c, a, b lie on the places 1, 2, 3. The places and the lines are as before.")
def places(c):
    page(c, FULL, 2.0)
    for x, state in ((3.2, "abc"), (10.0, moved("abc", "C3"))):
        card(c, (x, 2.5), state, 1.5, places=True, lines=True, dot=False)
        mark(c, (x, 2.5), 3, 0.17)
    around(c, (6.55, 1.95), 0.75, 20, 140)
    c.label((6.55, 3.05), "C_3", pos="center", color=TURN)
