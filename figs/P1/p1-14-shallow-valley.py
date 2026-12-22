"""P1, Chapter 14, fig:sti-shallow-valley. The valley of two argon atoms beside that of two hydrogen atoms, and enlarged."""

from _p1_09 import energy_at
from _p1_14 import EPS, HOT, PULL, R0, well

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(energy_at(74.14)) == -458


@figure("p1-14-shallow-valley", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two graphs of energy against distance from 0 to 800 picometres. On the left, on one scale, two hydrogen atoms "
            "have a valley 458 kilojoules per mole deep at 74 pm, and the curve of two argon atoms looks flat. On the "
            "right the argon curve enlarged 200 times: a valley 1.19 kilojoules per mole deep at 376 pm.")
def shallow_valley(c):
    f = ph.Frame(c, (0, 800), (-500, 200), box=(0, 0, 9.4, 7.0))
    f.axes("r", "E", "pm", "kJ/mol", xticks=(200, 400, 600), yticks=(-400, -200, 200), grid=False)
    c.path([f(0, 0), f(800, 0)], color="muted", width=0.6)
    ds = [d for d in (30 + k for k in range(311)) if energy_at(d) <= 190]
    f.curve((ds, [energy_at(d) for d in ds]), color=HOT)
    rs = [r for r in range(200, 790, 2) if well(r) <= 190]
    f.curve((rs, [well(r) for r in rs]), color=PULL)
    c.text(f(100, -400), "two H atoms", pos="right", color=HOT, gap=8)
    c.text(f(480, 0), "two Ar atoms", pos="below", color=PULL, gap=5)
    g = ph.Frame(c, (0, 800), (-2.5, 1.0), box=(12.6, 0, 22.0, 7.0))
    g.axes("r", "E", "pm", "kJ/mol", xticks=(200, 400, 600), yticks=(-2, -1, 1), grid=False)
    c.path([g(0, 0), g(800, 0)], color="muted", width=0.6)
    rs = [r for r in range(200, 790, 2) if well(r) <= 0.95]
    g.curve((rs, [well(r) for r in rs]), color=PULL)
    c.path([g(R0, 0), g(R0, -EPS)], color="ink", width=0.8, dash="dashed")
    g.point(R0, -EPS)
    c.text(g(R0, -EPS), "376 pm, \N{MINUS SIGN}1.19 kJ/mol", pos="below", gap=4)
