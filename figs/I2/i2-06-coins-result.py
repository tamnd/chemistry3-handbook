"""I2, Chapter 6, fig:spn-coins-result. The six rounds of the paper lab on a map of the two prices."""

from _i2_06 import AIMS, BETWEEN, METAL, bill, frame, page, say, tint
from chb.figlib import FULL, figure

ROUNDS = ((4, 7), (12, 7), (3, 9), (8, 5), (10, 13), (8, 8))


@figure("i2-06-coins-result", size=(FULL, 2.7), aspect="auto", kind="phase-map",
        alt="A map with the price of a step from 0 to 14 to the right and the price of a pair from 0 to 14 upward. The line of equal prices divides it. Above it, spread out wins: rounds 1, 3 and 5. Below it, together wins: rounds 2 and 4. "
            "Round 6 with 8 and 8 lies on the line.")
def coins_result(c):
    page(c, FULL, 2.7)
    g = frame(c, (0, 14.5), (0, 14.5), (1.1, 1.15, 8.0, 6.3))
    c.polygon([g(0, 0), g(14.5, 14.5), g(0, 14.5)], fill=tint(AIMS, 0.88), color=None, width=0)
    c.polygon([g(0, 0), g(14.5, 14.5), g(14.5, 0)], fill=tint(BETWEEN, 0.88), color=None, width=0)
    g.axes("", "", xticks=(0, 4, 8, 12), yticks=(0, 4, 8, 12), over=0.2, grid=False)
    c.segment(g(0, 0), g(14.5, 14.5), color="ink", width=1.4)
    for k, (gap, pair) in enumerate(ROUNDS):
        high, low = (bill(6, s, gap, pair)[2] for s in ("high", "low"))
        hue = AIMS if high < low else BETWEEN if low < high else METAL
        p = g(gap, pair)
        c.circle(p, 0.25, fill="white", color=hue, width=1.7)
        say(c, *p, str(k + 1), bold=True, hue=hue)
        y = 5.6 - 0.72 * k
        say(c, 8.6, y, f"{k + 1}", pos="right", bold=True, hue=hue)
        say(c, 9.2, y, f"step {gap}, pair {pair}:", pos="right")
        say(c, 11.9, y, f"{high} or {low}", pos="right", hue=hue, bold=True)
    say(c, 8.6, 6.3, "spread out or together:", pos="right", hue="muted")
    say(c, 4.5, 0.3, "price of a step", hue="muted")
    say(c, 1.1, 6.75, "price of a pair", pos="right", hue="muted")
