"""S13, Chapter 1, fig:ray-problem-voltages. The mean voltage of a tube with five metals as cathode, from thomson1897."""

import csv
import os

from _s13_01 import IRON, WIDE, figure, tint
from chb.figlib import physics as ph

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/S13/thomson-1897/extract/volts.csv"), encoding="utf-8") as f:
    VOLTS = [(r["cathode"], int(r["volts"])) for r in csv.DictReader(f)]


@figure("s13-01-problem-five-voltages", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Five bars for the voltage of the tube: aluminium 1800, lead 2100, tin 2400, copper 2600 and iron 2900 volts.")
def volts(c):
    ph.plot_frame(c, 0, 5, 0, 3500, x="", y=r"\text{voltage, V}", xticks=[], yticks=[0, 1000, 2000, 3000])
    for k, (metal, v) in enumerate(VOLTS):
        c.path([(k + 0.22, 0), (k + 0.78, 0), (k + 0.78, v), (k + 0.22, v)], closed=True, color="ink", width=0.7, fill=tint(IRON, 0.55))
        c.text((k + 0.5, v), str(v), pos="above", gap=2)
        c.label((k + 0.5, 0), rf"\smash{{\text{{{metal}}}}}\vphantom{{\text{{l}}}}", pos="below", gap=4)
