"""I2, Chapter 6, fig:spn-opening. Two iron salts on a balance over a magnet, with the readings computed from the table of 1929."""

import math

from _i2_06 import MAGNETS, METAL, NONMAGNETIC, page, pole, say, tube
from chb.figlib import FULL, figure


@figure("i2-06-opening-balance-and-magnet", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two tubes hang from a balance, each with its lower end between the poles of a magnet. Left a pale green salt, iron(II) sulfate with seven water: without the magnet 20.000 grams, with it 21.058. "
            "Right a yellow salt, potassium hexacyanidoferrate(II) with three water: without the magnet 20.000, with it 19.989.")
def opening_balance_and_magnet(c):
    page(c, FULL, 3.0)
    pull = lambda grams: 4 * math.pi * grams * 0.5e-4 / (2 * 4e-7 * math.pi) / 9.81 * 1000         # g; 0.5 cm^2, 1 T, 1 g/cm^3
    one, two = pull(MAGNETS["FeSO4.7H2O"][3][-1][1] * 1e-6), pull(NONMAGNETIC["K4[Fe(CN)6].3H2O"] * 1e-6)
    assert round(one, 3) == 1.058 and round(two, 3) == -0.011
    for x, hue, name, more, new, sign in ((3.3, "#A7D7B5", r"$\mathrm{FeSO_4 \cdot 7H_2O}$", "pale green", 20 + one, -1),
                                          (10.1, "#F2D46B", r"$\mathrm{K_4[Fe(CN)_6] \cdot 3H_2O}$", "yellow", 20 + two, 1)):
        c.rounded_rect(x - 2.6, 6.0, x + 2.6, 7.35, 0.12, color=METAL, width=1.2, fill="#F1F5F9")
        for k, (word, value) in enumerate((("magnet off", 20.0), ("magnet on", new))):
            say(c, x - 1.3 + 2.6 * k, 7.0, word, hue="muted")
            c.rounded_rect(x - 2.35 + 2.6 * k, 6.15, x - 0.25 + 2.6 * k, 6.75, 0.05, color=METAL, width=0.9, fill="white")
            say(c, x - 1.3 + 2.6 * k, 6.45, f"{value:.3f} g", bold=k == 1)
        c.segment((x, 6.0), (x, 4.9), color=METAL, width=1.0)
        tube(c, x, 1.35, 4.9, 0.66, hue)
        pole(c, x - 1.9, x - 0.55, 0.95, 2.35, "N", "#BE123C")
        pole(c, x + 0.55, x + 1.9, 0.95, 2.35, "S", "#1D4ED8")
        hand = 3.75 if sign < 0 else 3.45
        c.arrow((x + 0.7, hand), (x + 0.7, hand + sign * (1.0 if sign < 0 else 0.3)), width=2.0)
        say(c, x + 0.95, 3.5, "pulled in" if sign < 0 else "pushed out", pos="right")
        say(c, x - 0.6, 3.5, more, pos="left", hue="muted")
        say(c, x, 0.4, name)
