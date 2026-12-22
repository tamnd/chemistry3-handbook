"""P1, Chapter 13, fig:gas-balloon-in-the-cold. A balloon at the table and out of the freezer, to one scale."""

from _p1_13 import AIR, tint

from chb.figlib import BACK, figure

WARM, COLD, WIDE_CM = 295.15, 255.15, 25.0              # K, K, and cm across at the table
SMALL_CM = WIDE_CM * (COLD / WARM) ** (1 / 3)
assert round(COLD / WARM, 3) == 0.864 and round(SMALL_CM, 1) == 23.8


@figure("p1-13-balloon-in-the-cold", size=(3.6, 1.75), kind="drawing",
        alt="Two balloons beside each other, drawn to one scale above rulers. The first is 25 centimetres wide at 22 "
            "degrees Celsius. The second is 23.8 centimetres wide at 18 degrees below zero.")
def balloon_in_the_cold(c):
    k = 0.2
    for x, wide, words in ((0, WIDE_CM, r"$22\,^\circ\mathrm{C}$"), (8.4, SMALL_CM, r"$-18\,^\circ\mathrm{C}$")):
        r = k * wide / 2
        c.circle((x, r), r, color=AIR, width=1.2, fill=tint(AIR, 0.80), layer=BACK)
        c.polygon([(x - 0.22, -0.32), (x + 0.22, -0.32), (x, 0.02)], color=AIR, fill=tint(AIR, 0.4), width=0.8)
        c.text((x, r), words)
        c.segment((x - 2.5, -1.1), (x + 2.5, -1.1), width=1.0)
        for m in range(26):
            c.segment((x - 2.5 + k * m, -1.1), (x - 2.5 + k * m, -1.1 - (0.35 if m % 5 == 0 else 0.18)), width=0.5)
        for m in (0, 25):
            c.text((x - 2.5 + k * m, -1.95), str(m) + (" cm" if m else ""), size="footnotesize")
        for s in (1, -1):
            c.segment((x + s * r, r), (x + s * r, -1.1), color="muted", width=0.5, dash="dotted")
