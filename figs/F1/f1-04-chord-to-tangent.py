"""F1, Chapter 4, fig:slo-chord-to-tangent. The volume of a gas against its pressure: the chord turns into the tangent.

The still picture of interactive/gas-chord. One mole of an ideal gas at 298.15 K.
"""

from _f1_04 import AIR, NRT, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEPS = (1.0, 0.5, 0.1)                                # bar


def chord(d):
    """The slope between 1 bar and 1 + d bar (L/bar)."""
    return (NRT / (1 + d) - NRT) / d


assert [round(chord(d), 1) for d in STEPS] == [-12.4, -16.5, -22.5]


@figure("f1-04-chord-to-tangent", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the volume of one mole of gas against its pressure, a curve that falls and gets flatter. A straight "
            "line goes through the point at 1 bar and a second point, 1, 0.5 and 0.1 bar further on. Its slope is minus "
            "12.4, minus 16.5 and minus 22.5 litres per bar, and it comes closer to the dashed line that touches the curve "
            "at 1 bar.")
def chord_to_tangent(c):
    for i, d in enumerate(STEPS):
        f = ph.Frame(c, (0.5, 2.5), (0, 50), box=(7.4 * i, 0, 7.4 * i + 6.2, 6.4))
        f.axes("p" if i == 2 else "", "V" if i == 0 else "", "bar" if i == 2 else "", "L" if i == 0 else "",
               xticks=(1, 1.5, 2, 2.5), yticks=(0, 10, 20, 30, 40), yticklabels=None if i == 0 else [""] * 5, over=0.4)
        c.curve(f.fn(lambda p: NRT / p, 0.5, 2.5), color=AIR, width=1.4)
        c.segment(f(0.5, 1.5 * NRT), f(1.9, 0.1 * NRT), color="muted", width=0.8, dash="dashed")
        s = chord(d)
        c.segment(f(0.6, NRT - 0.4 * s), f(min(2.4, 1 - 0.9 * NRT / s), NRT + s * (min(2.4, 1 - 0.9 * NRT / s) - 1)),
                  color=SLOPE, width=1.2)
        for p in (1, 1 + d):
            c.point(f(p, NRT / p), color=SLOPE, r=2.3)
        c.text(f(2.5, 47), f"{d:g} bar", pos="left", gap=0)
        c.label(f(2.5, 40), f"{s:.1f}", pos="left", color=SLOPE, gap=0)
    c.text((0, -1.75), "slope of the straight line, in L/bar", pos="right", gap=0, color=SLOPE)
