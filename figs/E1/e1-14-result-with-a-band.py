"""E1, Chapter 14, fig:day-band. The result 46 plus or minus 2 beside the 40 of an invented carton."""

from _e1 import page
from _e1_14 import say

from chb.figlib import FILL, WIDE, figure
from chb.figlib import physics as ph


@figure("e1-14-result-with-a-band", size=(WIDE, 1.75), kind="graph",
        alt="A line of numbers from 34 to 54 milligrams in 100 millilitres. A dark band goes from 44 to 48 with a line at 46, a pale one from 42 to 50. The number "
            "of the carton, 40, lies outside both.")
def band(c):
    page(c, WIDE, 1.75)
    f = ph.Frame(c, (34, 54), (0, 1), box=(0.7, 1.3, 10.1, 3.6))
    f.axes(r"\text{vitamin C in 100 mL}", "", r"\text{mg}", "", xticks=[36, 40, 44, 48, 52], yticks=[])
    for d, fill in ((4, "#D9E3F7"), (2, "#9DB4E0")):
        c.path([f(46 - d, 0), f(46 + d, 0), f(46 + d, 0.72), f(46 - d, 0.72)], closed=True, color=None, fill=fill, layer=FILL)
    c.segment(f(46, 0), f(46, 0.72), color="#1D4ED8", width=1.8)
    c.segment(f(40, 0), f(40, 0.72), color="#B45309", width=1.8, dash="dashed")
    say(c, f(46, 0)[0], f(0, 0.72)[1] + 0.3, "your orange: 46 ± 2")
    say(c, f(40, 0)[0] - 0.15, f(0, 0.36)[1], "carton: 40", pos="left")
