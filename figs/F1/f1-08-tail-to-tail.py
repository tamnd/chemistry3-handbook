"""F1, Chapter 8, fig:vec-tail-to-tail. The bond angle needs two arrows with the same tail."""

from _f1_08 import FIRST, H1, H2, HEAVY, OH1, OH2, SECOND, O, between, nucleus

from chb.figlib import WIDE, figure

K = 2.2


@figure("f1-08-tail-to-tail", size=(WIDE, 2.4), kind="drawing",
        alt="Water twice. Left: both arrows start at the oxygen, and the angle between them is 104.48 degrees. Right: one arrow comes "
            "from a hydrogen into the oxygen and goes on as a dashed line, and the other arrow leaves the oxygen. The angle between the "
            "dashed line and the second arrow is 75.52 degrees.")
def tail_to_tail(c):
    c.fixed = 1.0
    for x, wrong in ((2.6, False), (7.6, True)):
        o, h1, h2 = ((x + K * p[0], 2.6 + K * p[1]) for p in (O, H1, H2))
        for p, symbol, side in ((o, "O", "above" if not wrong else "left"), (h1, "H", "left"), (h2, "H", "right")):
            nucleus(c, p, symbol)
            c.label(p, r"\mathrm{" + symbol + "}", pos=side, gap=11)
        if wrong:
            on = (o[0] - 0.9 * K * OH1[0], o[1] - 0.9 * K * OH1[1])
            c.arrow(o, on, color=FIRST, width=1.1, dash="dashed")
            c.arrow(h1, o, color=FIRST, width=HEAVY)
            c.arrow(o, h2, color=SECOND, width=HEAVY)
            c.angle(o, h2, on, r=22)
            c.text((o[0] + 0.85, o[1] + 0.02), f"{between(-OH1, OH2):.2f}°", pos="right", gap=0)
        else:
            c.arrow(o, h1, color=FIRST, width=HEAVY)
            c.arrow(o, h2, color=SECOND, width=HEAVY)
            c.angle(o, h1, h2, r=20)
            c.text((o[0], o[1] - 0.95), f"{between(OH1, OH2):.2f}°", pos="below", gap=0)
        c.text((x, 0.45), "one arrow in, one arrow out" if wrong else "both tails at the O", pos="center", color="muted")
    c.view(0, 10.6, 0.2, 4.6)
