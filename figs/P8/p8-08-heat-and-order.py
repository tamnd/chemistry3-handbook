"""P8, Chapter 8: the step into a ball at three temperatures, split into heat and order."""

from _p8_08 import ATTRACT, FULL, REPEL, SEAT, SHOWN, figure, page, rect, says, tint, words

INK = ((ATTRACT, "sum"), (REPEL, "heat"), (SEAT, "order"))


@figure("p8-08-heat-and-order", size=(FULL, 3.1), kind="graph",
        alt="Bars for three temperatures, in kilojoules per mole. At 10 degrees Celsius: sum minus 35, heat plus 7, order minus 42. At 25 "
            "degrees: minus 37, zero and minus 37. At 50 degrees: minus 40, minus 13 and minus 27.")
def heat(c):
    page(c, FULL, 3.1)
    zero, k = 5.9, 0.1
    for v in (-40, -30, -20, -10, 0):
        c.segment((1.3, zero + k * v), (13.2, zero + k * v), color="ink" if v == 0 else "light", width=1.0 if v == 0 else 0.6)
        words(c, 1.2, zero + k * v, f"{v}".replace("-", "−"), pos="left")
    words(c, 0.15, 7.35, "kJ/mol", pos="right", gap=0, colour="mutedtext")
    for g, (t, row) in enumerate(SHOWN.items()):
        x = 1.75 + 3.95 * g
        for j, v in enumerate(row):
            a = x + 1.1 * j
            rect(c, a, zero, a + 0.85, zero + k * v, INK[j][0], 1.0, tint(INK[j][0], 0.55 if j else 0.25))
            words(c, a + 0.42, zero + k * v + (0.27 if v >= 0 else -0.27), f"{v:+d}".replace("-", "−") if v else "0")
            words(c, a + 0.42, 1.0, INK[j][1], colour=INK[j][0])
        words(c, x + 1.53, 0.45, f"at {t} °C")
    says(c, 13.3, 7.35, "computed from the measured cmc")
