"""P8, Chapter 11, fig:dlv-two-tables. The table of push and pull as sticks, and their sums as points"""

from _p8_11 import BLUE, MARK, ORANGE, Paper, page, pull, push, says, total, words

from chb.figlib import figure


@figure("p8-11-two-tables-one-sum", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="A graph with the gap in steps of ten. At nine gaps from 0.3 to 20 nanometres an orange stick goes up for the push and a blue stick goes down for the pull. Black points are the sums. The points rise from 14 at 0.3 to 45 at 1 nanometre and then fall to nearly zero.")
def two_tables_one_sum(c):
    page(c, 5.3, 3.2)
    GAPS = (0.3, 0.5, 0.7, 1, 2, 3, 5, 10, 20)
    p = Paper(c, (1.4, 13.0), (1.25, 7.4), (0.25, 25), (-80, 90), True)
    p.bottom(GAPS, "gap in nm (steps of ten)")
    p.left([-80, -40, 0, 40, 80], "energy in $kT$", grid=True)
    c.segment(p.at(0.25, 0), p.at(25, 0), width=0.9)
    for h in GAPS:
        x, y = p.at(h, 0)
        c.segment((x - 0.09, y), (x - 0.09, p.at(h, push(h, 0.01))[1]), color=ORANGE, width=3.6)
        c.segment((x + 0.09, y), (x + 0.09, p.at(h, pull(h))[1]), color=BLUE, width=3.6)
    c.path([p.at(h, total(h, 0.01)) for h in GAPS], color="mutedtext", width=0.9, dash="dashed")
    for h in GAPS:
        c.circle(p.at(h, total(h, 0.01)), 0.1, fill="ink", color="white", width=0.8, layer=MARK)
    words(c, 9.4, 5.9, "push, up", colour=ORANGE, pos="right", size="small")
    words(c, 9.4, 5.45, "pull, down", colour=BLUE, pos="right", size="small")
    words(c, 9.4, 5.0, "points: the sums", pos="right", size="small")
    says(c, 13.2, 7.1, "computed for 10 mmol/L")
