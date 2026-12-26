"""O3, Chapter 3: speed of turning."""

from _o3_03 import BARRIER, speed
from _o3_03_draw import FULL, page, axes, FULL_INK, math, np, words, figure


@figure("o3-03-speed-of-turning", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The logarithm of the number of passages in one second against the temperature from 50 to 400 kelvin. The curve "
            "climbs steeply at first: 0.1 at 50 kelvin, 620 thousand at 100 kelvin, 2.3 thousand million at 200 kelvin and "
            "forty thousand million at 298 kelvin.")
def speed_of_turning(c):
    page(c, FULL, 2.6)
    at = axes(c, (1.7, 12.9, 1.15, 5.9), (40, 410), (-2, 12), [50, 100, 150, 200, 250, 300, 350, 400], [0, 2, 4, 6, 8, 10, 12], "temperature, K", "passages in one second",
              ywords=["1", *("$10^{" + str(n) + "}$" for n in (2, 4, 6, 8, 10, 12))])
    t = np.linspace(50, 400, 176)
    c.path([at(u, math.log10(speed(BARRIER, u))) for u in t], color=FULL_INK, width=1.7)
    for u, text, dy in ((100, "$6\\times 10^{5}$ at 100 K", 0), (200, "$2\\times 10^{9}$ at 200 K", -0.45), (298.15, "$4\\times 10^{10}$ at 298 K: one in 25 ps", -0.5)):
        p = at(u, math.log10(speed(BARRIER, u)))
        c.circle(p, 0.08, fill="white", color=FULL_INK, width=1.2)
        words(c, p[0] + 0.22, p[1] + dy - 0.05, text, pos="right")
    words(c, *at(63, 0.2), "one in a second at 55 K", pos="right")
    c.circle(at(55, math.log10(speed(BARRIER, 55))), 0.08, fill="white", color=FULL_INK, width=1.2)
