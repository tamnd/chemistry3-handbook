"""T3, Chapter 4, fig:svt-water-account. Heat to dry one kilogram of product against the strength of its solution."""

from _t3 import ENERGY, page, says
from _t3_04 import Paper, beside, dot, dry

from chb.figlib import figure


@figure("t3-04-water-account", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="A curve of the heat for one dry kilogram against the strength of the solution, from 1.6 to 30 percent. It falls steeply at first and then runs flat. Marks: 127 MJ at 2 percent, 23.3 at 10 and 10.4 at 20 percent.")
def water(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (1.5, 12.8), (1.5, 6.75), (0, 30), (0, 160))
    p.left(range(0, 161, 40), "heat for 1 kg of dry product, in MJ", grid=True)
    p.bottom(range(0, 31, 5), "product in the solution, in percent of the mass", grid=True)
    c.path([p.at(w / 10, dry(w / 1000)) for w in range(16, 301)], color=ENERGY, width=1.8)
    for w, says_ in ((2, "127 MJ at 2\\%"), (10, "23.3 MJ at 10\\%"), (20, "10.4 MJ at 20\\%")):
        q = p.at(w, dry(w / 100))
        dot(c, q, "dot", ENERGY, 0.1)
        beside(c, (q[0], q[1] + (0.0 if w == 2 else 0.1)), says_, "right" if w == 2 else "above", 0.22)
    says(c, 13.2, 7.35, "computed without using heat again")
