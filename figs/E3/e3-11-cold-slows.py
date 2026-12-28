"""E3, Chapter 11, fig:hur-cold-slows. The law of Arrhenius for three activation energies, set to 1 at 4 degrees Celsius."""

from _e3_11 import COLD, COMPUTED, FULL, HEAT, arrhenius, dashed, figure, graph, math, page, words


@figure("e3-11-cold-slows", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="How many times faster than at 4 degrees, on a scale with powers of ten, from 4 to 35 degrees. Three lines start at 1. At 20 "
            "degrees they are at 2.0 for 30 kilojoules per mole, 3.3 for 50 and 10.7 for 100.")
def cold(c):
    page(c, FULL, 2.75)
    f = graph(c, (4, 35), (0, 2), (1.3, 1.3, 9.9, 6.0), [4, 10, 15, 20, 25, 30, 35], [0, 1, 2], "temperature in °C", "times faster than at 4 °C", yl=["1", "10", "100"])
    ts = [4 + 0.5 * k for k in range(63)]
    dashed(c, f.P((20, 0)), f.P((20, 1.03)))
    for e, color in ((30, COLD), (50, COMPUTED), (100, HEAT)):
        f.trace(ts, [math.log10(arrhenius(e, t, 4)) for t in ts], color, 2.0)
        x, y = f.P((35, math.log10(arrhenius(e, 35, 4))))
        words(c, x + 0.25, y, f"{e} kJ/mol", pos="right", color=color)
        v = arrhenius(e, 20, 4)
        x, y = f.P((20, math.log10(v)))
        c.circle((x, y), 0.08, fill=color, color=color)
        words(c, x + (0.15 if e == 30 else -0.15), y + (-0.3 if e == 30 else 0.28), f"{v:.1f}", pos="right" if e == 30 else "left", color=color)
