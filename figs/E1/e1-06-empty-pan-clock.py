"""E1, Chapter 6, fig:pan-clock. The temperature of a pan of 0.8 kg aluminium on the heat, empty and with 50 mL of water.

C dT/dt = P - h A (T - 20) with C = 0.8 kg * 0.958 kJ/(kg K), h = 20 W/(m^2 K), A = pi (0.12 m)^2. With water the pan first warms to 100
degrees together with the water, waits until 2.257 kJ for each gram has gone into steam, and then climbs as the empty one does.
"""

import math

from _e1 import page
from _e1_06 import HOT, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOSS = 20 * math.pi * 0.12**2 / 1000                                                    # kilowatts for each degree
PAN, LIMIT, ROOM = 0.8 * 0.958, 260.0, 20.0


def run(power, water=0.0, mass_heat=PAN, end=400.0, dt=0.01):
    """The curve of time and temperature for a power in kilowatts and grams of water."""
    t, temp, left, out = 0.0, ROOM, water, []
    while t <= end:
        out.append((t, temp))
        flow = power - LOSS * (temp - ROOM)
        if left > 0 and temp >= 100:
            left -= flow * dt / 2.257
        else:
            temp += flow * dt / (mass_heat + (left * 4.19e-3 if left > 0 else 0))
        t += dt
    return out


def when(curve, goal=LIMIT):
    return next((t for t, temp in curve if temp >= goal), None)


@figure("e1-06-empty-pan-clock", size=(FULL, 2.7), kind="graph",
        alt="A graph of the temperature of a pan of 0.8 kilograms against time, with a dashed red line at 260 degrees. The empty pan at 2 kilowatts "
            "crosses the line after 97 seconds, the empty pan at 1 kilowatt after 207 seconds. A pan with 50 millilitres of water at 1 kilowatt "
            "stays at 100 degrees from about 80 to 200 seconds, then climbs and crosses the line after 346 seconds.")
def clock(c):
    page(c, FULL, 2.7)
    p = ph.Frame(c, (0, 400), (0, 350), box=(1.0, 1.15, 12.6, 5.75))
    p.axes("", "", "", "", xticks=[0, 100, 200, 300, 400], yticks=[0, 100, 200, 300])
    c.segment(p(0, LIMIT), p(400, LIMIT), color=HOT, width=1.0, dash="dashed")
    for power, water, colour, dash, at, words in ((2, 0, HOT, "solid", (74, 318), "empty, 2 kW"), (1, 0, "#B45309", "densely dashed", (214, 318), "empty, 1 kW"),
                                                  (1, 50, WATER, "solid", (130, 72), "50 mL of water, 1 kW")):
        curve = [q for q in run(power, water)[::100] if q[1] <= 345]
        p.curve(([a for a, _ in curve], [b for _, b in curve]), color=colour, dash=dash)
        t = when(run(power, water))
        c.circle(p(t, LIMIT), 0.09, fill=colour, color=colour, width=0.4)
        q = p(t, LIMIT)
        c.text((q[0] + 0.12, q[1] - 0.27), f"{round(t)} s", pos="right", gap=0)
        c.text(p(*at), words, pos="left" if power == 2 or (power == 1 and not water) else "right", gap=0)
    c.text((1.1, 6.3), "°C", pos="right", gap=0)
    c.text((6.8, 0.35), "time on the heat, seconds", pos="center")
    c.text(p(4, 276), "260 °C", pos="right", gap=0, color=HOT)


if __name__ == "__main__":
    for power, water in ((1, 0), (2, 0), (1, 50), (2, 50)):
        curve = run(power, water)
        k = LOSS / PAN
        exact = -math.log(1 - 240 * LOSS / power) / k
        print(power, water, "to 100:", when(curve, 100), "to 260:", when(curve), "leaves 100:", when(curve, 100.5), "no water, by formula:", round(exact, 1))
