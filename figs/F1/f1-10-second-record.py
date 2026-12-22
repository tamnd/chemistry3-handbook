"""F1, Chapter 10, fig:wav-second-record. The spectrum of a second record with a shorter step."""

import numpy as np

from _f1_10 import SUM
from _f1_10c import second_record

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NU = np.arange(-833, 834, 1.0)
SIZE = second_record(NU)
assert 250 < NU[SIZE.argmax()] < 262 and -430 < NU[:700][SIZE[:700].argmax()] < -414
assert np.allclose(second_record([-1410.5]), second_record([-1410.5 + 1 / 600e-6]))


@figure("f1-10-second-record", size=(FULL, 2.4), kind="graph",
        alt="A curve against the frequency from minus 833 to plus 833 Hz. It has two narrow peaks. One is at about minus 420 Hz, and the other one, about half "
            "as high again, is at about plus 256 Hz.")
def second_graph(c):
    f = ph.Frame(c, (-850, 850), (0, 3.2), box=(0, 0, 13.4, 4.2))
    f.axes(r"\nu", "", "Hz", "", xticks=tuple(range(-800, 801, 200)), yticks=(0, 1, 2, 3), over=(0.3, 0.3))
    for x in range(-840, 841, 20):
        c.tick(f(x, 0), (0, 0.5))
    c.curve(f.pts(NU, SIZE), color=SUM, width=1.2)
    c.view(-0.8, 15.4, -0.7, 4.8)
