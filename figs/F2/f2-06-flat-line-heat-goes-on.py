"""F2, Chapter 6, fig:bat-flat-line-heat-goes-on. One kilogram of water on a stove that gives it 1000 W: the temperature stops, and the heat that has gone in does not."""

from _f2_06 import COLD, CP, HOT, frame

from chb.figlib import FULL, figure

MASS, POWER, START, BOIL, VAPOUR = 1000.0, 1000.0, 20.0, 100.0, 2257.0
REACH = MASS * CP * (BOIL - START) / POWER / 60            # minutes until the water boils, with no heat lost
END = REACH + 10
GONE = 10 * 60 * POWER / VAPOUR                            # grams of vapour in the ten minutes after that
assert round(REACH, 1) == 5.6 and round(POWER * END * 60 / 1000, -1) == 930 and round(GONE) == 266


@figure("f2-06-flat-line-heat-goes-on", size=(FULL, 2.4), panels=2, kind="graph",
        alt="Two graphs over the same sixteen minutes. On the left the temperature of the water goes from 20 to 100 °C in 5.6 minutes and is then flat. On the right the heat that "
            "has gone in climbs on a straight line all the time, to 334 kJ at 5.6 minutes and to 934 kJ at 15.6 minutes. An arrow marks the 600 kJ of the last ten minutes.")
def flat(a, b):
    q = frame(a, (0, 16), (0, 110), (0, 5, 10, 15), (20, 100), "minutes", "°C", size=(8.6, 6.8), at=(1.35, 1.5))
    a.path([q(0, START), q(REACH, BOIL), q(END, BOIL)], color=COLD, width=2.0)
    a.text(q(10.6, 88), "flat for ten minutes", gap=0, size="small", color=COLD)
    q = frame(b, (0, 16), (0, 1030), (0, 5, 10, 15), (0, 500, 1000), "minutes", "heat that went in, kJ", size=(8.6, 6.8), at=(1.35, 1.5))
    first, last = POWER * REACH * 0.06, POWER * END * 0.06
    b.segment(q(REACH, first), q(END, first), width=0.7, color=COLD, dash="dashed")
    b.segment(q(REACH, 0), q(REACH, first), width=0.7, color=COLD, dash="dashed")
    b.arrow(q(END, first), q(END, last - 15), color=COLD, width=1.2)
    b.path([q(0, 0), q(END, POWER * END * 0.06)], color=HOT, width=2.0)
    b.text(q(15.8, 235), "600 kJ into vapour", pos="left", gap=0, size="small", color=COLD)
