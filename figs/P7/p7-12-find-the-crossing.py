"""P7, Chapter 12, fig:pou-find-the-crossing. Less oxygen, and a more eager iron."""

from _p7 import page
from _p7_12 import CEILING, MARK, STRUT, current, rest, say

from chb.figlib import FULL, figure

CASES = (("half the oxygen", CEILING / 2, 0.0), ("iron that gives ten times as much", CEILING, 1.0))
assert [round(rest(j, s), 3) for _, j, s in CASES] == [-0.488, -0.571]


@figure("p7-12-find-the-crossing", size=(FULL, 2.8), kind="graph",
        alt="Two pictures. Left: the ceiling of oxygen is half as high, and the crossing goes from -0.453 volts and 21.6 to -0.488 volts and 10.8. Right: the line of iron lies ten times "
            "higher, and the crossing goes to -0.571 volts, while the current stays 21.6.")
def find(c):
    page(c, FULL, 2.8)
    for k, (title, j, shift) in enumerate(CASES):
        x = 1.5 + 6.6 * k
        f = current(c, (x, 1.2, x + 5.1, 5.3), xr=(-0.7, 0.1), xt=(-0.6, -0.4, -0.2, 0), names=k == 0)
        old = f.lines(c, width=0.9, right=0.1)
        new = f.lines(c, ceiling=j, shift=shift, right=0.1, width=1.9)
        c.circle(old, 0.11, width=1.0, fill="white", layer=MARK)
        c.circle(new, 0.12, color="accent", fill="accent", layer=MARK)
        c.text((x - 0.1, 6.5), STRUT + title, pos="right", gap=1)
        e = f"−{-rest(j, shift):.3f} V"
        say(c, (new[0] + 0.1 if k == 0 else f.at(-0.49, 1)[0], new[1] - (0.12 if k == 0 else 0.62)), e, pos="below right" if k == 0 else "right", gap=2 if k == 0 else 0)
