"""P3, Chapter 4, fig:one-freeze-below-zero. Freezing in a bath below, at and above the freezing point."""

from _p3_04 import BIG, COLD, ENTROPY, STOCK, WATER, freezing, page, say, signed, tint

from chb.figlib import FULL, figure

H = 2.35
CASES = ((-10, "it freezes"), (0, "at rest"), (10, "it never freezes"))
assert [round(sum(freezing(t)), 2) + 0 for t, _ in CASES] == [0.81, 0, -0.8]


@figure("p3-04-freeze-below-zero", size=(FULL, H), kind="graph",
        alt="Three groups of bars for a bath of minus 10, 0 and plus 10 degrees. Water: minus 20.58, minus 22.00, minus 23.38 joules per kelvin. Bath: 21.39, 22.00, 22.57. Sums: 0.81, 0 and "
            "minus 0.80.")
def three(c):
    page(c, FULL, H)
    y0, k, w = 3.2, 1.75 / 23.4, 1.05
    for i, (t, what) in enumerate(CASES):
        x = 2.2 + 4.5 * i
        parts = freezing(t)
        s = sum(parts)
        say(c, x, 5.7, f"bath of {t} °C".replace("-", "−"))
        for v, dx, col, name in zip((*parts, s), (-1.25, 0, 1.25), (WATER, COLD, ENTROPY), ("water", "bath", "sum"), strict=True):
            y = y0 + v * k
            if abs(v) > 0.01:
                c.polygon([(x + dx - w / 2, y0), (x + dx + w / 2, y0), (x + dx + w / 2, y), (x + dx - w / 2, y)], fill=tint(col, 0.45), color=col, width=0.9)
            say(c, x + dx, y, f"${signed(v, 2)}$" if abs(v) > 0.01 else "$0$", col, "below" if v < -0.01 else "above", gap=3)
            say(c, x + dx, y0, name, "mutedtext", "above" if v < -0.01 else "below", gap=3)
        c.segment((x - 1.95, y0), (x + 1.95, y0), color=STOCK, width=0.9)
        say(c, x, 0.38, what, ENTROPY)
    for x in (4.45, 8.95):
        c.segment((x, 0.4), (x, 5.85), color="mutedtext", width=0.4, dash="dashed")
    assert 2.2 + 9 + 1.95 < BIG
