"""P1, Chapter 8, fig:pul-radii-against-z. The covalent radii of H to Ca."""

from _p1_08 import LEFT, RADIUS, ROW

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-08-radii-against-z", size=(FULL, 2.9), kind="graph",
        alt="The covalent radius of the elements hydrogen to calcium in picometres. It jumps up at lithium, 128, sodium, 166, "
            "and potassium, 203. After each jump it falls along the row, fast at first and then slowly, to 57 at fluorine and "
            "102 at chlorine.")
def radii(c):
    f = ph.Frame(c, (0, 20.6), (0, 220), box=(0, 0, 11.6, 4.9))
    f.axes("", r"\text{radius}", "", "pm", xticks=range(1, 21), yticks=range(0, 201, 50), grid=False,
           xticklabels=[rf"\smash[b]{{\mathrm{{{s}}}}}" for s in ROW])
    for a, b in ((1, 2), (3, 10), (11, 18), (19, 20)):
        f.curve((list(range(a, b + 1)), [RADIUS[ROW[z - 1]] for z in range(a, b + 1)]), color=LEFT, width=1.2)
    for a in (2, 10, 18):
        c.path([f(a, RADIUS[ROW[a - 1]]), f(a + 1, RADIUS[ROW[a]])], color="muted", width=0.7, dash="dashed")
    for z, s in enumerate(ROW, 1):
        c.point(f(z, RADIUS[s]), color=LEFT, r=2.2)
    for z, s in ((3, "Li"), (11, "Na"), (19, "K")):
        c.label(f(z, RADIUS[s]), str(RADIUS[s]), pos="above", color=LEFT, gap=4)
    c.text(f(6.2, 150), "a new shell begins", pos="center")
    c.text(f(14.9, 45), "the row fills, the pull grows", pos="center")
