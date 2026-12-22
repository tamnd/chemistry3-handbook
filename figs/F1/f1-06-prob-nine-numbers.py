"""F1, Chapter 6, fig:var-prob-nine-numbers. A rate for three temperatures and three concentrations, as a table with coloured cells."""

from _f1_06 import SURF

from chb.figlib import WIDE, figure, tint

T, C = (20, 30, 40), (0.10, 0.20, 0.30)
RATE = {(t, x): 10 * x * 2 ** ((t - 20) / 10) for t in T for x in C}              # in 1e-3 mol/(L s), made up
assert [round(RATE[t, x], 9) for t in T for x in C] == [1, 2, 3, 2, 4, 6, 4, 8, 12]


@figure("f1-06-prob-nine-numbers", size=(WIDE, 2.0), kind="drawing",
        alt="A table of nine rates in thousandths of a mole per litre and second. At 20 degrees they are 1.0, 2.0 and 3.0 for 0.10, 0.20 and "
            "0.30 moles per litre, at 30 degrees 2.0, 4.0 and 6.0, at 40 degrees 4.0, 8.0 and 12.0. The larger the rate, the darker the cell.")
def nine_numbers(c):
    w, h = 2.5, 1.05
    for i, t in enumerate(T):
        y = 2 * h - i * h
        c.text((-0.25, y + h / 2), f"{t} °C", pos="left")
        for j, x in enumerate(C):
            r = RATE[t, x]
            c.polygon([(j * w, y), (j * w + w, y), (j * w + w, y + h), (j * w, y + h)], fill=tint(SURF, 0.97 - 0.5 * r / 12), color="white", width=1.2)
            c.text((j * w + w / 2, y + h / 2), f"{r:.1f}", pos="center")
    for j, x in enumerate(C):
        c.text((j * w + w / 2, 3 * h + 0.3), f"{x:.2f}", pos="center")
    c.text((1.5 * w, 3 * h + 0.95), "concentration (mol/L)", pos="center")
    c.text((1.5 * w, -0.45), "rate, in $10^{-3}$ mol/(L s)", pos="center", color=SURF)
