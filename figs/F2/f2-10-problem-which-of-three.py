"""F2, Chapter 10, fig:mel-problem-which. Printed melting points of three white solids near 122 °C; the values stand in this program."""

import collections

from _f2_10 import MELT, STRANGER, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

VALUES = {"benzoic acid": [122.0] * 5 + [122.35] + [122.4] * 4 + [122.5] + [123.0] * 3, "2-naphthol": [122.0] * 3 + [123.0] * 2, "mandelic acid": [119.0, 119.0, 120.0, 122.0]}


@figure("f2-10-problem-which-of-three", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Three rows of marks between 116 and 128 degrees Celsius, for benzoic acid, 2-naphthol and mandelic acid. All three rows have marks in the grey band from 121 to 122 degrees "
            "or right beside it.")
def three(c):
    f = ph.Frame(c, (116, 128), (0, 3.1))
    c.path([tuple(f(121, 0)), tuple(f(122, 0)), tuple(f(122, 3.1)), tuple(f(121, 3.1))], closed=True, fill=tint(STRANGER, 0.8), color=None)
    f.axes(r"\text{melting point / °C}", "", xticks=list(range(116, 129, 2)), yticks=[], over=(1, 0.2))
    for i, (name, row) in enumerate(VALUES.items()):
        high = collections.Counter()
        for v in sorted(row):
            k = round(2 * v) / 2
            f.point(k, 2.15 - i + 0.13 * high[k], color=MELT, r=2.3)
            high[k] += 1
        c.text(f(124.3, 2.4 - i), name, pos="right", gap=0, size="small")
