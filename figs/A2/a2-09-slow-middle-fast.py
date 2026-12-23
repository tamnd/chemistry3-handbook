"""A2, Chapter 9, fig:exh-five. Two places 60 Hz apart and five rates of the jump between them."""

from _a2_09 import FULL, GREY, STRUT, figure, math, melted, page

RATES = ((5, "slow"), (40, "faster"), (133, "the melting point"), (1000, "fast"), (20000, "faster still"))
assert round(math.pi * 60 / math.sqrt(2)) == 133


@figure("a2-09-slow-middle-fast", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Five curves above each other. At 5 jumps a second two sharp lines stand 60 Hz apart. At 40 they are broad and closer together. At 133 there is one flat "
            "hill. At 1000 there is one line in the middle, still broad, and at 20 000 one sharp line in the middle.")
def five(c):
    page(c, FULL, 3.5)
    x0, x1, span = 3.0, 10.6, 75
    for hz in (30, -30):
        x = x0 + (span - hz) / (2 * span) * (x1 - x0)
        c.segment((x, 0.95), (x, 8.75), color="#D1D5DB", width=0.6, dash="dashed")
    for i, (k, words) in enumerate(RATES):
        y = 7.45 - 1.6 * i
        c.segment((x0, y), (x1, y), color="ink", width=0.5)
        melted(c, (x0, x1, y, y + 1.25), 60, k, 1.0, span)
        c.text((0.2, y + 0.5), STRUT + words, pos="right", gap=0)
        c.text((x1 + 0.3, y + 0.5), STRUT + (f"{k} per second" if k < 9999 else r"20\,000 per second"), pos="right", gap=0)
    y = 1.05
    for hz in (60, 30, 0, -30, -60):
        x = x0 + (span - hz) / (2 * span) * (x1 - x0)
        c.tick((x, y), (0, 1), length=5)
        c.text((x, y - 0.32), STRUT + f"${hz}$", color="mutedtext")
    c.text(((x0 + x1) / 2, 0.22), STRUT + "distance from the middle in Hz", color=GREY)
