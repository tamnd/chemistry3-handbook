"""F3, Chapter 2, fig:usi-problem-pendulum. Three pendulums, and the time of one swing there and back for two of them."""

from math import cos, pi, sin, sqrt

from _f3_02 import GOOD, POINT, tint

from chb.figlib import WIDE, figure

G = 9.81                                                 # m/s2
CASES = ((0.25, "1.0 s"), (1.00, "2.0 s"), (4.00, "?"))
assert [f"{2 * pi * sqrt(x / G):.1f}" for x, _ in CASES] == ["1.0", "2.0", "4.0"]
assert [f"{t / sqrt(x / G):.2f}" for x, t in ((0.25, 1.0), (1.0, 2.0))] == ["6.26", "6.26"]


@figure("f3-02-problem-pendulum", size=(WIDE, 2.6), kind="apparatus",
        alt="Three pendulums on one beam, drawn to one scale. The first is 0.25 metres long and needs 1.0 second for a swing there and back. The second is "
            "1.00 metre long and needs 2.0 seconds. The third is 4.00 metres long, and its time is a question mark.")
def pendulum(c):
    u, a = 1.75, 0.22
    c.segment((-1.5, 0), (15.5, 0), width=2.0)
    for (length, time), x in zip(CASES, (0.8, 5.6, 11.4), strict=True):
        r = length * u
        for s, dash in ((-1, "dashed"), (1, None)):
            end = (x + s * r * sin(a), -r * cos(a))
            c.segment((x, 0), end, color="muted" if dash else "ink", width=0.8, **({"dash": dash} if dash else {}))
            c.point(end, color=GOOD if not dash else tint(GOOD, 0.6), r=4)
        c.text((x + r * sin(a) + 0.45, -r * cos(a)), f"{length:.2f} m, {time}", pos="right", gap=0, color=POINT if time == "?" else "ink")
