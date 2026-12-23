"""P3, Chapter 4, fig:one-misconception-entropy-kept. Energy and entropy of one cup of coffee that gets cold."""

from _p3_04 import COLD, CUP, ENTROPY, HEAT, ROOM, STOCK, T_HOT, coffee, page, say, signed, tint

from chb.figlib import FULL, figure

H = 2.3
Q = CUP * (T_HOT - ROOM)
SYS, SURR = coffee(80)
assert round(Q) == 62700 and round(SYS + SURR, 1) == 19.3


@figure("p3-04-misconception-entropy-kept", size=(FULL, H), kind="graph",
        alt="Two groups of three bars. Energy: the coffee minus 62.7 kilojoules, the room plus 62.7, sum 0. Entropy: the coffee minus 194.6 joules per kelvin, the room plus 213.9, sum plus 19.3.")
def two(c):
    page(c, FULL, H)
    y0, w = 2.95, 1.15
    for x, head, vals, k, unit in ((3.2, "energy, kJ", (-Q / 1000, Q / 1000, 0), 1.7 / 62.7, "kept"), (10.2, "entropy, J/K", (SYS, SURR, SYS + SURR), 1.7 / 213.9, "made")):
        say(c, x, 5.55, head, "ink" if unit == "kept" else ENTROPY)
        for v, dx, col, name in zip(vals, (-1.7, 0, 1.7), (HEAT, COLD, ENTROPY), ("coffee", "room", "sum"), strict=True):
            if v:
                y = y0 + v * k
                c.polygon([(x + dx - w / 2, y0), (x + dx + w / 2, y0), (x + dx + w / 2, y), (x + dx - w / 2, y)], fill=tint(col, 0.45), color=col, width=0.9)
            say(c, x + dx, y0 + v * k, f"${signed(v)}$" if v else "$0$", col, "below" if v < 0 else "above", gap=3)
            say(c, x + dx, y0, name, "mutedtext", "above" if v < 0 else "below", gap=3)
        c.segment((x - 2.6, y0), (x + 2.6, y0), color=STOCK, width=0.9)
        say(c, x, 0.3, "nothing is left" if unit == "kept" else "something is left, and it is new", "mutedtext")
    c.segment((6.7, 0.4), (6.7, 5.7), color="mutedtext", width=0.4, dash="dashed")
