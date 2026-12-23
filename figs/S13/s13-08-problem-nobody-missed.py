"""S13, Chapter 8, fig:men-problem-nobody-missed. The step of the mass between the elements known in 1869, in two rows."""

from _s13 import page
from _s13_cards import card

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (["Na", "Mg", "Al", "Si", "P", "S", "Cl", "K", "Ca"], ["Zn", "As", "Se", "Br", "Rb", "Sr"])
STEP = [[(a, b, card(b).mass - card(a).mass, card(b).Z - card(a).Z > 1) for a, b in zip(r, r[1:])] for r in ROWS]


@figure("s13-08-problem-nobody-missed", size=(FULL, 2.5), kind="graph",
        alt="Bars for the step of the mass. " + "; ".join(f"{a} to {b} {d:.1f}" + (", something missing" if m else "") for r in STEP for a, b, d, m in r) + ".")
def missed(c):
    page(c, FULL, 2.5)
    for box, steps in (((1.1, 1.1, 7.6, 5.4), STEP[0]), ((9.0, 1.1, 13.2, 5.4), STEP[1])):
        g = ph.Frame(c, (0, len(steps)), (0, 11), box=box)
        g.axes("", r"\text{Step of the mass, u}", "", "", xticks=(), yticks=(0, 2, 4, 6, 8, 10))
        for k, (a, b, d, m) in enumerate(steps):
            p, q = g(k + 0.18, 0), g(k + 0.82, d)
            colour = "#BE123C" if m else "#0F6868"
            c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=colour, width=0.8, fill=colour)
            c.label(((p[0] + q[0]) / 2, q[1]), f"{d:.1f}", pos="above", size="footnotesize", gap=2, tick=True)
            c.label(((p[0] + q[0]) / 2, 0.8), rf"\mathrm{{{a}}}", pos="center", size="footnotesize")
            c.label(((p[0] + q[0]) / 2, 0.35), rf"\mathrm{{{b}}}", pos="center", size="footnotesize")
