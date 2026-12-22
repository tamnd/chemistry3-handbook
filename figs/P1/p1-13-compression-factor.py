"""P1, Chapter 13, fig:gas-compression-factor. The room of a real gas over the room by the law, at 300 K."""

from _p1_13 import AIR, PUSH
from _p1_13_real import VOLUME, factor

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-13-compression-factor", size=(FULL, 2.6), panels=2, ratios=(1, 1.35), kind="graph",
        alt="Two graphs of the measured room of a gas over the room by the law, at 300 kelvin. Up to 100 bar nitrogen stays at "
            "1, and carbon dioxide falls to 0.58 at 60 bar. Up to 1000 bar nitrogen rises: 1.06 at 200 bar, 1.25 at 400 "
            "and 1.97 at 1000.")
def compression_factor(a, b):
    f = ph.Frame(a, (0, 100), (0, 1.2), box=(0, 0, 6.0, 5.2))
    f.axes("p", "", "bar", "", [0, 20, 40, 60, 80, 100], [0, 0.2, 0.4, 0.6, 0.8, 1.0], grid=False)
    g = ph.Frame(b, (0, 1000), (0, 2.2), box=(0, 0, 8.0, 5.2))
    g.axes("p", "", "bar", "", [0, 250, 500, 750, 1000], [0, 0.5, 1, 1.5, 2], grid=False)
    for h, c, top in ((f, a, 100), (g, b, 1000)):
        c.segment(h(0, 1), h(top, 1), width=0.9, dash="dashed")
    for gas, colour, name, at in (("N2", AIR, "\\mathrm{N_2}", (80, 1.09)), ("CO2", PUSH, "\\mathrm{CO_2}", (74, 0.5))):
        data = [(p, factor(p, v)) for p, v in VOLUME[gas].items() if p <= 100]
        a.curve([f(*q) for q in data], color=colour, width=0.7, dash="dotted")
        for q in data:
            a.point(f(*q), color=colour, r=2.6)
        a.label(f(*at), name, color=colour, pos="center")
    data = [(p, factor(p, v)) for p, v in VOLUME["N2"].items()]
    b.curve([g(*q) for q in data], color=AIR, width=0.7, dash="dotted")
    for q in data:
        b.point(g(*q), color=AIR, r=2.6)
    b.label(g(640, 1.78), "\\mathrm{N_2}", color=AIR, pos="center")
    b.text(g(1000, 0.78), "the law", size="footnotesize", pos="left")
    a.text(f(27, 1.1), "the law", size="footnotesize")
    for h, c in ((f, a), (g, b)):
        c.text((0, 5.95), "room, real over law", pos="right", size="footnotesize")
