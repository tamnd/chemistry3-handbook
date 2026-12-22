"""F2, Chapter 6, fig:bat-late-heat. Two flasks with the same reagent, one warm and one cold. After the addition the bath is taken away.

A computed example with 100 g of water and 30 kJ, three times as much as in the text. The bath takes 1 W for each kelvin; without a bath the room, at 20 °C, takes or gives 0.1 W for each kelvin.
In the cold flask the half-life is 60 min at 0 °C and halves with each 10 K."""

import math

from _f2_06 import COLD, CP, HOT, frame, tint

from chb.figlib import FULL, figure

END, STOP = 120, 30


def run(half, start, dt=0.02):
    T, w, line = start, 0.0, []
    for i in range(int(END / dt) + 1):
        t = i * dt
        if i % 50 == 0:
            line.append((t, T, w))
        k = math.log(2) / (half * 2 ** (-(T - start) / 10))
        used = k * w * dt
        w += (dt / STOP if t < STOP else 0) - used
        out = (T - start) if t < STOP else 0.1 * (T - 20)
        T += (30000 * used - out * dt * 60) / (100 * CP)
    return line


A, B = run(1, 20.0), run(60, 0.0)


TOP = max((v, t) for t, v, w in B)
assert round(TOP[0]) == 60 and round(TOP[1]) == 54 and round(100 * dict((t, w) for t, v, w in B)[30.0]) == 81
assert round(max(v for t, v, w in A)) == 37 and dict((t, v) for t, v, w in B)[30.0] < 5


@figure("f2-06-late-heat", size=(FULL, 3.0), kind="graph",
        alt="The temperature of two flasks against time for two hours. The addition lasts 30 minutes in both, and then the bath is taken away. The warm flask begins at 20 °C, climbs from the first "
            "minute to 37 °C and cools slowly after the addition. The cold flask begins at 0 °C and shows less than 5 °C at the end of the addition. Then it climbs to 60 °C, although nothing more goes in.")
def late(c):
    q = frame(c, (0, END), (0, 65), (0, 30, 60, 90, 120), (0, 20, 40, 60), "minutes", "°C", size=(16, 8.0), at=(1.3, 1.4))
    c.path([q(0, 0), q(30, 0), q(30, 65), q(0, 65)], closed=True, color=None, fill=tint("muted", 0.88))
    c.text(q(15, 60), "the reagent goes in", gap=0, size="small", color="muted")
    c.path([q(t, v) for t, v, w in A], color=HOT, width=2.0)
    c.path([q(t, v) for t, v, w in B], color=COLD, width=2.0)
    c.text(q(9, 40), "warm flask", gap=0, size="small", color=HOT)
    c.text(q(66, 60.5), "cold flask", pos="right", gap=0, size="small", color=COLD)
    c.path([q(39, 7.5), q(31, 5.2)], arrow="->", width=1.0)
    c.text(q(39.8, 7.5), "81 percent of the reagent waits", pos="right", gap=0, size="small")
