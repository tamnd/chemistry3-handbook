"""P7, Chapter 11, fig:imp-turn-the-supply. Three supplies and three steps."""

from _p7 import page
from _p7_11 import STEP, STRUT, WALK, impedance, plane, say, sweep, trace

from chb.figlib import FULL, figure

LEFT = tuple((c, STEP, WALK / c) for c in (10, 1, 0.2))                       # mmol/L at 1 mA/cm^2
RIGHT = tuple((j, STEP / j, WALK) for j in (0.5, 1, 10))                      # mA/cm^2 at 1.0 mmol/L


@figure("p7-11-turn-the-supply", size=(FULL, 2.75), kind="graph",
        alt="Two graphs with the same scale. Left: a half circle of the same step for three concentrations. For 10 millimoles per litre it comes down nearly to the axis, for 1 a line climbs behind it, and for 0.2 the arc is only a shoulder on the line. "
            "Right: three exchange currents at the same concentration. For 0.5 the arc is large, for 1 it is half as large, and for 10 almost only the line is left.")
def supply(c):
    page(c, FULL, 2.75)
    for k, (cases, unit, head) in enumerate(((LEFT, "mmol/L", "the supply changes"), (RIGHT, "mA/cm²", "the step changes"))):
        f = plane(c, 1.35 + 6.55 * k, 1.25, 0.0785, (0, 69), (0, 50), (0, 20, 40, 60), (0, 20, 40))
        for n, (value, step, walk) in enumerate(cases):
            zs = [impedance(nu, step=step, walk=walk) for nu in sweep(1e6, 0.02, 700)]
            zs = [z for z in zs if z.real < 67 and -z.imag < 48]
            trace(c, f, zs, width=1.7 if value == 1 else 1.1, color="accent" if value == 1 else "ink", dash=("solid", "solid", "dashed")[n])
            x, y = {(0, 10): (53, 10), (0, 1): (33, 20), (0, 0.2): (17, 38), (1, 0.5): (17, 32), (1, 1): (43, 9.5), (1, 10): (26, 43)}[k, value]
            say(c, f(x, y), f"{value:g} {unit}", color="accent" if value == 1 else "ink", pos="center", gap=0)
        c.text((f(40, 0)[0], 6.3), STRUT + r"\textbf{" + head + "}")
