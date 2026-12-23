"""F2, Chapter 5, fig:mak-warm-flask. The volume of the water that has 100 mL at 20 degrees, against the temperature, from the density formula of NIST."""

from _f2_05 import PUSH, WATER, rise, water_density

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def volume(t):
    """mL, for a mass of water that has 100 mL at 20 degrees."""
    return 100 * water_density(20) / water_density(t)


assert round(volume(25) - volume(15), 2) == 0.21 and round(volume(30) - 100, 2) == 0.26 and round(rise(volume(30) - 100, 1.2), 1) == 2.3


@figure("f2-05-warm-flask", size=(WIDE, 2.8), kind="graph",
        alt="A curve of the volume of water against the temperature from 5 to 35 degrees. It passes through 100 millilitres at 20 degrees, is nearly flat below 10 degrees and climbs "
            "faster and faster to 100.42 at 35 degrees. A dot at 30 degrees stands at 100.26 millilitres, which is 2.3 millimetres above the ring on the scale at the right.")
def warm(c):
    f = ph.Frame(c, (5, 36), (99.75, 100.5), box=(0, 0, 8.0, 5.0))
    f.axes(r"\text{temperature (°C)}", r"\text{volume (mL)}", "", "", xticks=(5, 10, 15, 20, 25, 30, 35), yticks=(99.8, 100.0, 100.2, 100.4),
           yticklabels=("99.8", "100.0", "100.2", "100.4"))
    c.helper(f(5, 100), f(36, 100))
    c.path([f(5 + 0.5 * i, volume(5 + 0.5 * i)) for i in range(61)], color=WATER, width=1.4)
    x = f(36, 100)[0] + 0.7
    c.segment((x, f(5, 99.8)[1]), (x, f(5, 100.45)[1]), width=0.7)
    for mm in (-1, 0, 1, 2, 3, 4):                                   # 1 mm of the neck is 0.113 mL
        y = f(5, 100 + mm / rise(1, 1.2))[1]
        c.segment((x, y), (x + 0.12, y), width=0.7)
        c.text((x + 0.15, y), "ring" if mm == 0 else str(mm).replace("-", "−"), pos="right", size="footnotesize")
    c.text((x + 0.1, f(5, 100.45)[1] + 0.05), "mm", pos="above", size="small")
    p, q = f(30, volume(30)), f(20, 100)
    c.helper(p, (x, p[1]))
    c.circle(p, 0.1, fill=PUSH, color=PUSH)
    c.circle(q, 0.08, fill="white", color="ink")
    c.text(p + (-0.15, 0.1), "filled at 30 °C", pos="above left", color=PUSH, gap=1)
