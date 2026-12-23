"""Q1, Chapter 2, fig:box-lab-led-circuit. Two batteries, the row of resistors, one LED and the meter on the two legs of the LED."""

from _q1_02 import FULL, GREY, INK, WALL, math, page, text, tint

from chb.figlib import figure

COLOURS = "real"
H = 3.1
BANDS = ("#7A4A21", "#111111", "#7A4A21", "#C9A227")              # 100 ohm, 5 %


@figure("q1-02-lab-led-circuit", size=(FULL, H), kind="apparatus",
        alt="A closed circuit. At the left a holder with two batteries of 1.5 volts. From its plus a wire goes to a row of five resistors of 100 ohms along the top. From the last one a wire goes down to the long leg of "
            "a red LED, and the short leg goes back to the minus of the holder along the bottom. The two tips of a meter touch the two legs of the LED.")
def circuit(c):
    page(c, FULL, H)
    top, low, xl, xr = 6.2, 1.0, 1.7, 9.3
    c.path([(xl, 5.45), (xl, top), (2.6, top)], color="#C62828", width=1.6)
    c.path([(xl, 1.55), (xl, low), (xr, low), (xr, 2.55)], color=INK, width=1.6)
    # the holder with the two batteries, plus at the top
    c.rounded_rect(xl - 0.62, 1.55, xl + 0.62, 5.45, 0.12, color=GREY, fill=tint(GREY, 0.8), width=0.8)
    for y in (1.75, 3.55):
        c.rounded_rect(xl - 0.42, y, xl + 0.42, y + 1.55, 0.08, color=INK, fill="#D9B45B", width=0.8)
        c.path([(xl - 0.42, y), (xl + 0.42, y), (xl + 0.42, y + 0.95), (xl - 0.42, y + 0.95)], closed=True, color=None, fill="#3A3F45")
        c.rounded_rect(xl - 0.15, y + 1.55, xl + 0.15, y + 1.68, 0.03, color=INK, fill="#C9CED4", width=0.6)
        text(c, xl, y + 1.25, "+", INK, gap=0)
    text(c, xl - 0.75, 5.2, "+", INK, "left", gap=1, size="normalsize")
    text(c, xl - 0.75, 1.8, "$-$", INK, "left", gap=1, size="normalsize")
    text(c, xl + 0.7, 3.5, r"2 $\times$ 1.5 V", INK, "right", gap=3)
    # the resistors
    step = 1.28
    for i in range(5):
        x = 2.6 + step * i
        c.segment((x, top), (x + step, top), color=INK, width=1.2)
        c.rounded_rect(x + 0.24, top - 0.2, x + 1.04, top + 0.2, 0.1, color=INK, fill="#E3CFA4", width=0.7)
        for k, col in enumerate(BANDS):
            a = x + 0.36 + 0.14 * k + (0.06 if k == 3 else 0)
            c.path([(a, top - 0.19), (a + 0.07, top - 0.19), (a + 0.07, top + 0.19), (a, top + 0.19)], closed=True, color=None, fill=col)
    c.path([(2.6 + 5 * step, top), (xr, top), (xr, 4.35)], color=INK, width=1.6)
    text(c, 2.6 + 2.5 * step, top - 0.3, r"five resistors of 100 $\Omega$, never fewer than one", INK, "below", gap=4)
    # the LED: long leg up at the resistors, light to the left
    a, b = 4.35, 2.55
    c.path([(xr, a), (xr, 3.85), (xr - 0.75, 3.85)], color=WALL, width=1.8)
    c.path([(xr, b), (xr, 3.35), (xr - 0.75, 3.35)], color=WALL, width=1.8)
    c.path([(xr - 0.75, 3.2), (xr - 0.75, 4.0), (xr - 1.45, 4.0)] + [(xr - 1.45 + 0.4 * math.cos(t), 3.6 + 0.4 * math.sin(t)) for t in [math.pi * (0.5 + k / 20) for k in range(21)]] + [(xr - 1.45, 3.2)],
           closed=True, color="#8E1B1B", fill="#EF5350", width=0.9)
    for d in (-0.3, 0, 0.3):
        c.arrow((xr - 2.1, 3.6 + d), (xr - 2.75, 3.6 + 1.7 * d), color="#EF5350", width=1.1)
    text(c, xr - 2.9, 3.6, "to the paper", INK, "left", gap=1)
    text(c, xr - 0.15, 4.4, "long leg", INK, "left", gap=1)
    text(c, xr - 0.15, 2.7, "short leg", INK, "left", gap=1)
    # the meter
    c.rounded_rect(11.1, 2.5, 12.9, 4.5, 0.15, color=INK, fill="#F2C230", width=0.9)
    c.path([(11.3, 3.6), (12.7, 3.6), (12.7, 4.25), (11.3, 4.25)], closed=True, color=INK, fill="#DDE5D4", width=0.6)
    text(c, 12.0, 3.92, "1.86 V", INK)
    text(c, 12.0, 3.05, "V", INK, size="normalsize")
    c.path([(11.1, 3.2), (10.5, 3.2), (10.3, 4.15), (xr + 0.06, 4.15)], color="#C62828", width=1.1)
    c.path([(11.1, 2.8), (10.4, 2.8), (xr + 0.06, 2.8)], color=INK, width=1.1)
    for y in (4.15, 2.8):
        c.point((xr, y), color=INK, r=2.0)
    text(c, 12.0, 4.5, "meter", INK, "above", gap=3)
