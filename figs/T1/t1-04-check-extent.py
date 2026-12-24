"""T1, Chapter 4, Section 2. fig:rxb-check-extent. Hydrogen in a stream of oxygen: three lines without names."""

from _t1 import MASS, page, words
from _t1_04 import react

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.1
FEED, NU = {"H2": 6, "O2": 5, "H2O": 0}, {"H2": -2, "O2": -1, "H2O": 2}
END = min(FEED[s] / -k for s, k in NU.items() if k < 0)
assert END == 3 and react(FEED, (END, NU)) == {"H2": 0, "O2": 2, "H2O": 6}


@figure("t1-04-check-extent", size=(FULL, H), kind="graph",
        alt="Three straight lines without names against the extent from 0 to 3 moles per second. One begins at 6 and falls to zero at 3. One begins at 5 and falls to 2. One begins at zero and rises to 6. A question asks which line is the hydrogen, and what has run out at the end.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 3.5), (0, 7), box=(1.5, 1.2, 8.9, 7.0))
    f.axes(r"\dot\xi", r"\dot n_\mathrm{out}", "mol/s", "mol/s", xticks=range(4), yticks=range(8))
    for s, k in NU.items():
        c.path([f(0, FEED[s]), f(END, FEED[s] + k * END)], color=MASS, width=2.0)
        for x in (0, END):
            c.point(f(x, FEED[s] + k * x), color=MASS, r=2.6)
    words(c, 11.5, 5.2, ["Which line", "is the hydrogen?"])
    words(c, 11.5, 3.2, ["What has run out", "at the extent 3?"])
