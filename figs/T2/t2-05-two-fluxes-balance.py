"""T2, Chapter 5, fig:cnv-two-fluxes-balance. The heat that comes to the wet cloth and the heat that the vapour takes away."""

from _t2 import HEAT, MOLECULES, says, words
from _t2_05 import MARK, graph, heat_in, heat_out, page, wet

from chb.figlib import FULL, figure

T, RH, H = 25.0, 0.5, 40.0
STOP = wet(T, RH)
assert abs(heat_in(T, STOP, H) - heat_out(STOP, T, RH, H)) < 0.1


@figure("t2-05-two-fluxes-balance", size=(FULL, 3.0), kind="graph",
        alt="Two lines against the temperature of the cloth from 14 to 25 degrees. The heat from the air falls to zero at 25 degrees. The "
            "heat that the vapour takes climbs from nearly zero. They cross at 17.6 degrees and about 300 watts for each square metre.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.5, 9.4, 6.6), (14, 25), (0, 500), [14, 16, 18, 20, 22, 24], [0, 100, 200, 300, 400, 500], "temperature of the cloth in °C",
              "heat flux in W/m²")
    c.path([g(14, heat_in(T, 14, H)), g(25, 0)], color=HEAT, width=2.0)
    run = [14 + 0.1 * k for k in range(111)]
    c.path([g(t, heat_out(t, T, RH, H)) for t in run if 0 <= heat_out(t, T, RH, H) <= 500], color=MOLECULES, width=2.0)
    p = g(STOP, heat_in(T, STOP, H))
    c.segment(p, (p[0], 1.5), color="ink", width=0.8, dash="dashed")
    c.circle(p, 0.1, fill="ink", color="ink", width=0.5, layer=MARK)
    words(c, p[0] + 0.12, 1.85, "17.6 °C: it stops here", pos="right")
    words(c, 9.7, 2.6, "heat that comes", pos="right", colour=HEAT)
    words(c, 9.7, 2.2, "from the air", pos="right", colour=HEAT)
    words(c, 9.7, 6.2, "heat that the", pos="right", colour=MOLECULES)
    words(c, 9.7, 5.8, "vapour takes away", pos="right", colour=MOLECULES)
    c.arrow(g(15.5, 24), g(17.1, 24), color="mutedtext", width=0.9)
    words(c, *g(16.3, 62), "gets warmer", colour="mutedtext")
    c.arrow(g(23.2, 440), g(21.2, 440), color="mutedtext", width=0.9)
    words(c, *g(22.6, 475), "gets colder", colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
