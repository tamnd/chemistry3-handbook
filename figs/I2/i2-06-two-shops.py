"""I2, Chapter 6, fig:spn-two-shops. Six electrons in two shops, with the bill of each way to sit."""

from _i2_06 import bill, fill, hook, page, panel, say, seats
from chb.figlib import FULL, figure


@figure("i2-06-two-shops", size=(FULL, 3.25), aspect="auto", kind="drawing",
        alt="Two shops with six electrons each, three low and two high places, and a pair costs 7. Shop A, a step up costs 4: spread out is 2 times 4 plus 1 times 7, 15 coins, with a hook; together below is 3 times 7, 21 coins. "
            "Shop B, a step up costs 12: spread out is 2 times 12 plus 7, 31 coins; together below is 21 coins, with a hook.")
def two_shops(c):
    page(c, FULL, 3.25)
    for k, (letter, gap, rise) in enumerate((("A", 4, 1.0), ("B", 12, 3.0))):
        x0 = 0.1 + 6.7 * k
        panel(c, x0, 0.1, x0 + 6.55, 8.15)
        say(c, x0 + 0.3, 7.75, f"Shop {letter}: a step up costs {gap}, a pair costs 7", pos="right")
        for j, spin in enumerate(("high", "low")):
            x = x0 + 1.85 + 2.95 * j
            seats(c, x, 2.75, fill(6, spin), w=0.66, gap=rise + 0.35)
            up, pairs, cost = bill(6, spin, gap, 7)
            say(c, x, 2.3, "spread out" if spin == "high" else "together below", hue="muted")
            say(c, x, 1.6, rf"${up} \times {gap} + {pairs} \times 7$")
            say(c, x - 0.15, 0.95, f"{cost} coins", bold=True)
            if cost == min(bill(6, s, gap, 7)[2] for s in ("high", "low")):
                hook(c, x + 1.05, 0.95, 0.17)
