"""F2, Chapter 4, fig:wei-tool-and-share. The allowed error of new glass as a share of its volume, from NBS Circular 602.

Values "to contain" for the flasks and the cylinders (Tables 9 and 12), "to deliver" for the pipettes (Table 10), in mL.
"""

import math

from _f2_04 import PUSH, STEEL, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FLASK = {5: 0.02, 10: 0.02, 25: 0.03, 50: 0.05, 100: 0.08, 200: 0.10, 500: 0.15, 1000: 0.30}
CYLINDER = {5: 0.05, 10: 0.08, 25: 0.14, 50: 0.20, 100: 0.35, 250: 0.65, 500: 1.1, 1000: 2.0}
PIPETTE = {2: 0.006, 5: 0.01, 10: 0.02, 25: 0.03, 50: 0.05, 100: 0.08, 200: 0.10}


@figure("f2-04-tool-and-share", size=(WIDE, 2.95), aspect="auto", kind="graph",
        alt="A graph with logarithmic axes: the allowed error in percent against the volume of the tool, from 2 to 1000 millilitres. The cylinders go "
            "from 1 percent at 5 millilitres to 0.2 percent at 1000. The flasks go from 0.4 to 0.03 percent, and the pipettes from 0.3 to 0.05 percent.")
def tool_and_share(c):
    log = math.log10
    f = ph.Frame(c, (0, 3.05), (-2, 0.25))
    xt, yt = [1, 10, 100, 1000], [0.01, 0.1, 1]
    f.axes("", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[log(t) for t in yt], yticklabels=["0.01", "0.1", "1"],
           over=(0.08, 0.1))
    c.text(f(0.02, 0.42), "allowed error, in percent of the volume", pos="right", gap=2)
    c.text(f(3.12, -2), "mL", pos="right", gap=4)
    for v, e in PIPETTE.items():
        f.point(log(v), log(100 * e / v), color=STEEL, r=4.6)
        f.point(log(v), log(100 * e / v), color="white", r=3.7)
    for data, colour, words, at, pos in ((CYLINDER, PUSH, "cylinders", 100, "above right"), (FLASK, WATER, "flasks", 1000, "below left"),
                                         (PIPETTE, STEEL, "pipettes", 2, "below")):
        pts = [(log(v), log(100 * e / v)) for v, e in data.items()]
        if data is not PIPETTE:
            c.path([f(*p) for p in pts], color=colour, width=1.1)
            for p in pts:
                f.point(*p, color=colour, r=2.4)
        c.text(f(log(at), log(100 * data[at] / at)), words, pos=pos, color=colour, gap=6)
