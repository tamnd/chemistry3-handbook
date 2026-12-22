"""F1, Chapter 13, fig:num-no-steps. The computed curve of lemon juice with soda, and what three far constants would give."""

from _f1_13 import C_LEMON, CITRIC, LEMON, MINUS, PLUS, SODA, lemon_ph

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FAR = (3.0, 7.0, 11.0)                                 # an acid that nobody has: its constants lie 4 apart
assert max(b - a for a, b in zip(LEMON[:-1], LEMON[1:-1], strict=False)) < 1.2


@figure("f1-13-no-steps", size=(FULL, 3.2), kind="graph",
        alt="The pH against moles of sodium for each mole of citric acid, from 0 to 3. The curve of citric acid climbs evenly from 1.8 through "
            "the points 2.92, 3.67, 4.37, 5.03 and 5.73 and shoots up to 9.54 only at 3. A dashed curve of an invented acid with constants "
            "that lie four units apart has clear steps at 1 and at 2 and none at 3.")
def no_steps(c):
    f = ph.Frame(c, (0, 3), (0, 12), box=(0, 0, 13.5, 7))
    f.axes(r"\mathrm{Na}", r"\mathrm{pH}", r"mol\ per\ mol\ of\ acid", "", xticks=SODA, yticks=range(0, 13, 2), over=0.3)
    c.curve(f.fn(lambda n: lemon_ph(n, C_LEMON, FAR), 0, 2.999, n=600), color="muted", width=1.2, dash="dashed")
    c.curve(f.fn(lemon_ph, 0, 2.9999, n=1500), color=MINUS, width=1.9)
    for n, p in zip(SODA, LEMON, strict=True):
        c.points([f(n, p)], color=PLUS, r=2.8)
        c.text(f(n, p), f"{p:.2f}", pos="below right" if n < 3 else "right", gap=4, color=PLUS)
    c.text(f(1.8, 2.4), "citric acid", pos="center", color=MINUS)
    c.text(f(0.2, 9.4), "an invented acid with 3, 7 and 11", pos="right", gap=0, color="muted")
    assert CITRIC == (2.96, 4.38, 5.68)
