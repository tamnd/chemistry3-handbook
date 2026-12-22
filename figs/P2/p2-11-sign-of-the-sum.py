"""P2, Chapter 11, fig:ele-sign-of-the-sum. Three pairs: a positive voltage, none, and a negative one."""

from _p2_11 import BLUE, COPPER, ELECTRON, ZINC, electron
from _p2_11_table import E0

from chb.figlib import FULL, figure, tint

COLOURS = "real"         # metals, solutions and an indicator: no other colours in dark mode

CASES = (("Zn", "Cu", "by itself"), ("Cu", "Cu", "nothing happens"), ("Cu", "Zn", "only if you push"))


@figure("p2-11-sign-of-the-sum", size=(FULL, 2.3), kind="graph",
        alt="Three pictures. First, zinc on the left and copper on the right: the right step is 1.10 volts lower for "
            "an electron, and the electrons fall to it by themselves. Second, copper on both sides: the steps have the same "
            "height, the voltage is zero and nothing happens. Third, copper on the left and zinc on the right: the "
            "right step is higher, the voltage is minus 1.10 volts, and the electrons go only if you push them.")
def signs(c):
    k = -1.9
    for n, (left, right, words) in enumerate(CASES):
        x = 6.4 * n
        a, b = k * E0[left], k * E0[right]
        for xx, key, y in ((x, left, a), (x + 2.6, right, b)):
            colour = COPPER if key == "Cu" else ZINC
            c.path([(xx, -1.35), (xx + 1.5, -1.35), (xx + 1.5, y), (xx, y)], closed=True, color=None,
                   fill=tint(BLUE if key == "Cu" else "muted", 0.8))
            c.segment((xx, y), (xx + 1.5, y), width=3.0, color=colour)
            c.text((xx + 0.75, -1.1), key)
        electron(c, (x + 1.2, a + 0.2), 0.15)
        if n != 1:
            c.arrow((x + 1.5, a + 0.3), (x + 2.75, b + 0.35), width=1.0, dash="solid" if n == 0 else "dashed",
                    color=ELECTRON)
        e = E0[right] - E0[left]
        c.text((x + 2.05, 2.35), "0 V" if n == 1 else f"{e:+.2f} V".replace("-", "−"))
        c.text((x + 2.05, -1.8), words)
