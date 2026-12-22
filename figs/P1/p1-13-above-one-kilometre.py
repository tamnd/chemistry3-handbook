"""P1, Chapter 13, fig:gas-above-one-kilometre. Of 1000 molecules of nitrogen, those faster than 1000 m/s at 300 K and 1000 K."""

from _p1_13 import AIR, PUSH, tint
from _p1_13_speed import MASS, faster, mean

from chb.figlib import FULL, figure

WIDE, HIGH = 50, 20
FAST = {T: round(1000 * faster(1000, MASS["N2"], T)) for T in (300, 1000)}
assert FAST == {300: 11, 1000: 338} and [round(mean(MASS["N2"], T)) for T in FAST] == [476, 869]


@figure("p1-13-above-one-kilometre", size=(FULL, 1.9), panels=2, kind="particles",
        alt="Two fields of 1000 small dots. In the first, for 300 kelvin, 11 dots are orange. In the second, for 1000 kelvin, "
            "338 dots are orange, a third of the field.")
def above_one_kilometre(*panels):
    for c, (T, n) in zip(panels, FAST.items(), strict=True):
        c.view(-0.8, WIDE - 0.2, -0.8, HIGH - 0.2)
        c.caption = f"{T} K, mean speed {round(mean(MASS['N2'], T))} m/s: {n} of 1000"
        for k in range(WIDE * HIGH):
            p = (k // HIGH, HIGH - 1 - k % HIGH)
            c.circle(p, 0.36, n=10, fill=PUSH if k < n else tint(AIR, 0.7), color="none", width=0)
