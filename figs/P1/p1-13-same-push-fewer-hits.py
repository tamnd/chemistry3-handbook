"""P1, Chapter 13, fig:gas-same-push-fewer-hits. One pressure at 300 K and at 600 K: fewer hits, and each one is harder."""

from _p1_13 import AIR, PUSH
from _p1_13_box import H, counter, crowd, mean, same_in

from chb.figlib import FULL, figure

assert same_in("same-push-fewer-hits")
COLD, HOT = mean(24, 300), mean(48, 600)
assert abs(HOT[0] / COLD[0] - 0.5**0.5) < 1e-6 and abs(HOT[1] / COLD[1] - 2**0.5) < 1e-6 and abs(HOT[2] / COLD[2] - 1) < 1e-6


@figure("p1-13-same-push-fewer-hits", size=(FULL, 3.0), kind="particles",
        alt="Two boxes with 40 balls at one pressure: 24 nanometres long at 300 kelvin and 48 nanometres long at 600 "
            "kelvin. Under each box a line for 100 picoseconds has a tick for each hit on the piston. The hot gas has "
            "fewer ticks, and they are higher.")
def same_push_fewer_hits(c):
    for x, L, T, (rate, _, bar) in ((0, 24.0, 300, COLD), (38, 48.0, 600, HOT)):
        crowd(c, x, 0, L, T, AIR if T == 300 else PUSH)
        c.text((x + L / 2, H + 1.8), f"{T} K")
        w = 28
        s = x + (L - w) / 2 if T == 600 else x
        counter(c, s, -14, L, T, w, 10)
        c.text((s + w / 2, -18.4), f"mean: {rate:.0f} hits in 1 ns, {bar:.2f} bar")
