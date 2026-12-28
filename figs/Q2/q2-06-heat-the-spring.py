"""Q2, Chapter 6, fig:ens-heat-the-spring. The still picture of the moving figure: a spring of 200 per centimetre at 298.15 K."""

from _q2_06 import FLY, FULL, GREY, HYBRID, ROOM, SHAKE, SMALL, TURN, exp, figure, num, page, rect, words

H = 2.9
WAVE = 200
FOUR = (num.zero(WAVE), num.warm(WAVE), ROOM * num.shake(WAVE) / 1000)
SUM = FOUR[0] + FOUR[1] - FOUR[2]
assert [f"{v:.2f}" for v in FOUR] == ["1.20", "1.47", "2.66"] and abs(SUM) < 0.02


@figure("q2-06-heat-the-spring", size=(FULL, H), kind="graph",
        alt="Left: a ladder with equal steps of 200 per centimetre, with bars for the shares of the levels at 298.15 kelvin: 62, 24, 9, 3 and 1 percent. Right: four bars in kilojoules per mole: zero point 1.20, "
            "heat 1.47, minus TS minus 2.66, and together 0.01.")
def f(c):
    page(c, H)
    x = num.HC_K * WAVE / ROOM
    q = 1 / (1 - exp(-x))
    for i in range(6):
        y = 1.8 + 0.8 * i
        share = exp(-i * x) / q
        c.segment((0.8, y), (2.6, y), width=1.4)
        rect(c, 2.75, y - 0.14, 2.75 + 3.6 * share, y + 0.14, color=SHAKE, fill=SHAKE, k=0.7, width=0.6)
        words(c, 2.9 + 3.6 * share, y, f"{100 * share:.0f}\\%", pos="right", size=SMALL, color=SHAKE)
    words(c, 0.5, 6.7, "the levels and their shares", pos="right")
    words(c, 0.8, 0.95, rf"wave {WAVE} cm$^{{-1}}$, 298.15 K", pos="right", size=SMALL, color=GREY)
    base, k = 4.0, 0.85
    c.segment((7.2, base), (13.1, base), width=0.9)
    for i, (s, v, color) in enumerate((("zero point", FOUR[0], SHAKE), ("heat", FOUR[1], TURN), ("$-TS$", -FOUR[2], HYBRID), ("together", SUM, FLY))):
        a = 7.4 + 1.45 * i
        if abs(v) > 0.02:
            rect(c, a, base, a + 0.95, base + k * v, color=color, fill=color, k=0.75)
        words(c, a + 0.47, base + k * v + (0.27 if v > 0 else -0.27), f"{v:.2f}".replace("-", "$-$"), size=SMALL, color=color)
        words(c, a + 0.47, 0.75, s, size=SMALL, color=color)
    words(c, 7.2, 6.7, "what it adds, in kJ/mol", pos="right")
