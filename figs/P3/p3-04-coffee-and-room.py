"""P3, Chapter 4, fig:one-coffee-and-room. The entropy of coffee and room for eight temperatures at the start."""

from _p3_04 import BIG, COLD, CUP, ENTROPY, HEAT, STOCK, coffee, page, say, signed, tint

from chb.figlib import FULL, figure

H = 3.6
START = (80, 60, 40, 25, 20, 10, 5, 0)
SUMS = [sum(coffee(t)) for t in START]
assert [round(x, 2) for x in SUMS] == [19.3, 8.92, 2.33, 0.15, 0, 0.62, 1.42, 2.55] and min(SUMS) == SUMS[4] and CUP == 1045


@figure("p3-04-coffee-and-room", size=(FULL, H), kind="graph",
        alt="Two rows of bars for a start at 80, 60, 40, 25, 20, 10, 5 and 0 degrees. Upper row: the coffee has minus 194.6 at 80 degrees and the room 213.9; the bars shrink to nothing at 20 degrees "
            "and change sides below. Lower row: the sum is 19.3, 8.9, 2.3, 0.15, 0, 0.62, 1.4 and 2.6 joules per kelvin, never below zero.")
def rows(c):
    page(c, FULL, H)
    x0, step, w = 1.35, 1.55, 0.42
    k = 1.55 / 214
    up, low = 5.75, 1.05
    say(c, 0, 8.55, "(a) coffee and room, J/K", pos="right", gap=0)
    say(c, 0, 3.45, "(b) the sum, J/K, on a scale ten times finer", ENTROPY, "right", gap=0)
    for i, t in enumerate(START):
        x = x0 + i * step
        a, b = coffee(t)
        for v, dx, col in ((a, -w / 2, HEAT), (b, w / 2, COLD)):
            if abs(v) > 0.5:
                y = up + v * k
                c.polygon([(x + dx - w / 2, up), (x + dx + w / 2, up), (x + dx + w / 2, y), (x + dx - w / 2, y)], fill=tint(col, 0.45), color=col, width=0.8)
                if i in (0, 1, 2, 7):
                    say(c, x + dx, y, f"${signed(v, 0)}$", col, "above" if v > 0 else "below", gap=2, size="small")
        s = a + b
        if s > 0.01:
            c.polygon([(x - w / 2, low), (x + w / 2, low), (x + w / 2, low + s * 10 * k), (x - w / 2, low + s * 10 * k)], fill=tint(ENTROPY, 0.45), color=ENTROPY, width=0.8)
        say(c, x, low + s * 10 * k, f"${signed(s, 1 if s > 10 else 2)}$" if s > 0.01 else "$0$", ENTROPY, "above", gap=2)
        say(c, x, low, f"{t} °C", "mutedtext", "below", gap=3)
    for y in (up, low):
        c.segment((0.4, y), (BIG, y), color=STOCK, width=0.9)
    say(c, x0 - w - 0.12, up - 0.8, "coffee", HEAT, "left", gap=0, size="small")
    say(c, x0 + w + 0.12, up + 0.8, "room", COLD, "right", gap=0, size="small")
