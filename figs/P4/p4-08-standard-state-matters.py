"""P4, Chapter 8, fig:pas-standard-state-matters. One constant and two standards: the pass stays, the start moves."""

from _p4_08 import FORMED, FULL, INK, PASS, R, SMALL, USED, boxed, height, math, page, text, tint

from chb.figlib import figure

H = 2.9
T, K2 = 298.15, 1.0e6
CP = 1e5 / (R * T) / 1e3                                 # mol/L in a gas of 1 bar
GC, GP = height(K2, T), height(K2 * CP, T)
assert (round(GC, 1), round(GP, 1), round(GP - GC, 1), round(CP, 4)) == (38.8, 46.7, 8.0, 0.0403)
TOP, SCALE = 6.2, 0.105


@figure("p4-08-standard-state-matters", size=(FULL, H), kind="drawing",
        alt="Two columns with the same pass at the top. Left, partners at 1 mole per litre start 38.8 kilojoules per mole below it. Right, partners at 1 bar, 0.040 moles per litre, start "
            "46.7 below it. The two starts differ by 8.0.")
def standards(c):
    page(c, FULL, H)
    c.segment((1.1, TOP), (12.4, TOP), color=PASS, width=2.0)
    text(c, 6.75, TOP + 0.45, "the pass: the same step, the same constant", PASS)
    for x, g, k, name, thin in ((3.2, GC, FORMED, r"both partners at 1 mol/L", 14), (10.3, GP, USED, r"both partners at 1 bar, 0.040 mol/L", 3)):
        y = TOP - SCALE * g
        c.segment((x - 1.9, y), (x + 1.9, y), color=k, width=2.0)
        c.arrow((x, y + 0.04), (x, TOP - 0.05), color=k, width=1.4, both=True)
        c.text((x, (y + TOP) / 2), f"{g:.1f} kJ/mol", pos="right", gap=6, color=k)
        text(c, x, y - 0.35, name, k, size=SMALL)
    yc, yp = TOP - SCALE * GC, TOP - SCALE * GP
    c.segment((5.1, yc), (7.3, yc), color=FORMED, width=0.7, dash="dashed")
    c.segment((6.2, yp), (8.4, yp), color=USED, width=0.7, dash="dashed")
    c.arrow((6.75, yp), (6.75, yc), color=INK, width=1.0, both=True)
    c.text((6.75, (yc + yp) / 2), "8.0", pos="right", gap=5, color=INK)
