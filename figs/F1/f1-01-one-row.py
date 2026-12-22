"""F1, Chapter 1, fig:uni-one-row. The row for 25 °C of a table of diffusion coefficients, and two ways to copy it."""

from _f1_01 import DIFFUSION, NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

ROWS = (20, 25, 30)


@figure("f1-01-one-row", size=(FULL, 2.3), kind="drawing",
        alt="A small table for water. The head of its second column is D times ten to the nine, square metres per second. In the row "
            "for 25 degrees Celsius stands 2.296. Two arrows go to two notebooks. Anna writes 2.296 times ten to the nine square "
            "metres per second, Ben writes 2.296 times ten to the minus nine.")
def one_row(c):
    c.fixed = 1.0
    c.polygon([(0, 0.3), (5.6, 0.3), (5.6, 4.9), (0, 4.9)], fill="#F6F4EE", color="muted", width=0.7)
    c.text((0.3, 4.35), "water", pos="right", gap=0)
    c.text((0.3, 3.45), "°C", pos="right", gap=0)
    c.text((5.3, 3.45), r"$D\times 10^{9}$, m²/s", pos="left", gap=0)
    c.segment((0.2, 2.95), (5.4, 2.95), color="ink", width=0.9)
    for i, t in enumerate(ROWS):
        y = 2.4 - 0.75 * i
        if t == 25:
            c.polygon([(0.1, y - 0.34), (5.5, y - 0.34), (5.5, y + 0.34), (0.1, y + 0.34)], fill=tint(NUMBER, 0.8), color="none", width=0)
        c.text((0.3, y), str(t), pos="right", gap=0)
        c.text((5.3, y), f"{DIFFUSION[t]:.3f}", pos="left", gap=0, color=NUMBER if t == 25 else "ink")
    for y, name, power, colour in ((3.75, "Anna", "9", UNIT), (1.05, "Ben", "-9", WHOLE)):
        c.polygon([(7.6, y - 0.85), (13.3, y - 0.85), (13.3, y + 0.85), (7.6, y + 0.85)], fill="white", color=colour, width=1.1)
        c.text((7.9, y + 0.4), name, pos="right", gap=0, color=colour)
        c.text((7.9, y - 0.35), rf"$D = 2.296\times 10^{{{power}}}$ m²/s", pos="right", gap=0)
        c.arrow((5.75, 1.65), (7.45, y), color=colour, width=1.3)
