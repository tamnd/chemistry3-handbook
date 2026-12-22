"""P1, Chapter 8, fig:pul-affinity-bars. The electron affinities of H to Ar."""

from _p1_08 import LEFT, PUSH, ROW
from _p1_08_take import TAKES

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

NAMES = ROW[:18]


@figure("p1-08-affinity-bars", size=(FULL, 2.7), kind="graph",
        alt="A column for each element from hydrogen to argon with its electron affinity in electronvolts. The two highest are "
            "chlorine, 3.6, and fluorine, 3.4. Sulfur has 2.1, oxygen 1.5, silicon 1.4 and carbon 1.3. Helium, beryllium, "
            "nitrogen, neon, magnesium and argon have a small cross on the axis and no column.")
def bars(c):
    f = ph.Frame(c, (0, 18.8), (0, 4), box=(0, 0, 11.6, 4.4))
    f.axes("", r"E_\mathrm{ea}", "", "eV", xticks=range(1, 19), yticks=(0, 1, 2, 3, 4), grid=False,
           xticklabels=[rf"\smash[b]{{\mathrm{{{s}}}}}" for s in NAMES])
    for z, s in enumerate(NAMES, 1):
        e = TAKES[s]
        if e:
            c.polygon([f(z - 0.32, 0), f(z + 0.32, 0), f(z + 0.32, e), f(z - 0.32, e)], fill=tint(LEFT, 0.35), color=LEFT, width=0.7)
            c.label(f(z, e), f"{e:.1f}", pos="above", gap=2, size="footnotesize", tick=True)
        else:
            x, y = f(z, 0.16)
            for d in (1, -1):
                c.segment((x - 0.09, y - 0.09 * d), (x + 0.09, y + 0.09 * d), color=PUSH, width=1.2)
