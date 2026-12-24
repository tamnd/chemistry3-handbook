"""P7, Chapter 4, fig:lay-check-which-current. Three traces, first at 10 and then at 40 mV/s. Invented numbers."""

from _p7 import STRUT, page
from _p7_04 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TRACES = (("I", 1.0, 4.0), ("II", 3.0, 3.0), ("III", 2.0, 3.5))
assert TRACES[0][2] == 4 * TRACES[0][1] and TRACES[1][2] == TRACES[1][1]


@figure("p7-04-check-which-current", size=(FULL, 2.15), kind="graph",
        alt="Three graphs of the current in microamperes against the time. In each one the speed changes from 10 to 40 millivolts for each second in the "
            "middle. Trace I steps from 1 to 4. Trace II stays at 3. Trace III steps from 2 to 3.5.")
def traces(c):
    page(c, FULL, 2.15)
    for k, (name, one, two) in enumerate(TRACES):
        x0 = 1.0 + 4.35 * k
        f = ph.Frame(c, (0, 2), (0, 5), box=(x0, 0.95, x0 + 3.3, 4.2))
        f.axes("", "", "", "", xticks=(), yticks=(0, 1, 2, 3, 4), over=0.12)
        names(c, f, "time", "current, µA" if k == 0 else "", down=0.42, up=0.22)
        c.segment(f(1, 0), f(1, 4.6), width=0.7, dash="dashed", color="muted")
        f.curve(([0, 1, 1, 2], [one, one, two, two]), width=1.6)
        c.text(f(0.5, 4.75), STRUT + "10 mV/s", color="mutedtext")
        c.text(f(1.5, 4.75), STRUT + "40 mV/s", color="mutedtext")
        c.text((x0 + 1.65, 5.05), STRUT + r"\textbf{" + name + "}")
