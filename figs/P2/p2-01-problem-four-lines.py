"""P2, Chapter 1, fig:eqp-problem-four-lines. Four amounts against the extent, with no names, for the reader to find the reaction."""

from _p2_01 import CO2, MARK, OXYGEN, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NU, START, END = (-1, -3, 2, 3), (2.0, 4.5, 0.0, 0.0), 1.5
assert min(n / -v for n, v in zip(START, NU, strict=True) if v < 0) == END                       # line B ends the reaction
ALT = ("Graph of four amounts against the extent, from 0 to 1.5 mol. Line A falls from 2.0 to 0.5 mol, line B falls "
       "from 4.5 mol to zero, line C rises from zero to 3.0 mol, and line D rises from zero to 4.5 mol.")


@figure("p2-01-problem-four-lines", size=(WIDE, 2.7), aspect="auto", alt=ALT, kind="graph")
def problem_four_lines(c):
    f = ph.Frame(c, (0, 1.75), (0, 5.0))
    f.axes("\\xi", "n", "mol", "mol", xticks=[0, 0.5, 1.0, 1.5], yticks=[0, 1, 2, 3, 4, 5])
    for name, v, n, colour, dash in zip("ABCD", NU, START, (MARK, OXYGEN, CO2, WATER), (None, None, "dashed", "dashed"),
                                        strict=True):
        f.curve(([0, END], [n, n + v * END]), color=colour, width=1.6, **({"dash": dash} if dash else {}))
        if name == "B":
            c.text(f(0.25, 3.75), name, pos="above right", gap=2, color=colour)
        else:
            c.text(f(END, n + v * END), name, pos="right", gap=4, color=colour)
