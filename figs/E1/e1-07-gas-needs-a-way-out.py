"""E1, Chapter 7, fig:bak-gas-needs-a-way-out. The same dough in an open glass and behind a lid, as a scheme."""

from _e1_07 import dough, page

from chb.figlib import FULL, figure

H = 2.7
RED, BLUE = "#BE123C", "#1D4ED8"


@figure("e1-07-gas-needs-a-way-out", size=(FULL, H), panels=2, kind="drawing",
        alt="Two glasses with the same dough. Over the open one two blue arrows go up into the air. The other one has a lid, and red arrows press from the inside against "
            "the lid and the walls.")
def gas_needs_a_way_out(a, b):
    for c in (a, b):
        page(c, FULL / 2 - 0.1, H)
        dough(c, 3.2, 0.8, 3.0, 4.3, 2.3, n=34, seed=5, r=(0.06, 0.2))
    for x in (2.6, 3.8):
        a.path([(x, 4.0), (x, 6.1)], color=BLUE, width=1.4, arrow="->")
    a.text((3.2, 6.5), "open: the gas leaves")
    b.path([(1.5, 5.1), (4.9, 5.1), (4.9, 5.6), (1.5, 5.6)], closed=True, color="ink", width=1.3, fill="light")
    for p, q in (((3.2, 4.0), (3.2, 4.95)), ((2.5, 4.1), (1.85, 4.1)), ((3.9, 4.1), (4.55, 4.1)), ((2.6, 4.35), (2.1, 4.9)), ((3.8, 4.35), (4.3, 4.9))):
        b.path([p, q], color=RED, width=1.4, arrow="->")
    b.text((3.2, 6.5), "closed: the pressure climbs")
