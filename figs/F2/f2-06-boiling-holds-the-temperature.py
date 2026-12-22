"""F2, Chapter 6, fig:bat-boiling-holds-the-temperature. A computed example: 250 g of water in an oil bath that goes to 120 °C and later to 140 °C.

The heat through the glass is K times the difference between bath and flask, with K = 5 W/K. The flask stops at 100 °C and all the rest makes vapour."""

from _f2_06 import COLD, HOT, frame

from chb.figlib import FULL, figure

K, M, CP, HV = 5.0, 250.0, 4.18, 2257.0


def bath(t):
    if t < 15:
        return 20 + 100 * t / 15
    return 120 if t < 45 else min(140.0, 120 + 20 * (t - 45) / 5)


T, line, steam, dt = 20.0, [], [], 0.01
for i in range(7501):
    t = i * dt
    if i % 25 == 0:
        line.append((t, T))
        steam.append((t, K * (bath(t) - T) if T >= 100 else 0.0))
    T = min(100.0, T + K * (bath(t) - T) / (M * CP) * dt * 60)
START = next(t for t, v in line if v >= 99.99)
assert steam[-1][1] == 200 and dict(steam)[40.0] == 100
assert round(100 * 600 / HV) == 27 and round(200 * 600 / HV) == 53      # g of vapour in ten minutes


@figure("f2-06-boiling-holds-the-temperature", size=(FULL, 2.9), kind="graph",
        alt="A graph of temperature against time for 75 minutes. The bath climbs to 120 °C, stays there, and after 45 minutes goes to 140 °C. The water in the flask climbs behind it, reaches 100 °C and stays "
            "there to the end. Between the two lines stands how much vapour comes in ten minutes: 27 grams with the bath at 120 °C and 53 grams with the bath at 140 °C.")
def holds(c):
    q = frame(c, (0, 75), (0, 150), (0, 15, 30, 45, 60, 75), (0, 50, 100, 150), "minutes", "°C", size=(16.0, 7.6), at=(1.3, 1.4))
    c.path([q(t, v) for t, v in line], color=COLD, width=2.0)
    c.path([q(t, bath(t)) for t in (0, 15, 45, 50, 75)], color=HOT, width=2.0)
    c.text(q(64, 148), "bath", gap=0, size="small", color=HOT)
    c.text(q(60, 91), "water in the flask", gap=0, size="small", color=COLD)
    for t, g in ((38, 27), (72, 53)):
        c.path([q(t, bath(t) - 2), q(t, 102)], arrow="->", width=1.2)
        c.text((q(t, 0)[0] - 0.2, q(t, (bath(t) + 100) / 2)[1]), f"{g} g of vapour in 10 min", pos="left", gap=0, size="small")
