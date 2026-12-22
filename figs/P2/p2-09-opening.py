"""P2, Chapter 9, fig:buf-opening. Drops of vinegar into water and into a mixture, both with cabbage juice."""

from _p2_08 import KA
from _p2_09 import CITRIC, juice, juice_colour, ph_of

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

DROPS = (0, 1, 2, 10, 40, 80, 130)
ACID_IN_A_DROP = 0.05 * 0.83                           # mmol: a drop of 0.05 mL of vinegar with 0.83 mol/L
CITRATE, SODA = 1000 / 192.12, 1100 / 84.01            # mmol in 1.0 g of citric acid and in 1.1 g of baking soda


def water(n):
    v = 100 + 0.05 * n
    return ph_of(0, [(n * ACID_IN_A_DROP / v, (KA,))])


def mixture(n):
    """Citric acid and baking soda; all the carbon dioxide has left."""
    v = 100 + 0.05 * n
    return ph_of(SODA / v, [(CITRATE / v, CITRIC), (n * ACID_IN_A_DROP / v, (KA,))])


ROWS = (("water", [water(n) for n in DROPS]), ("mixture", [mixture(n) for n in DROPS]))
assert [f"{x:.1f}" for x in ROWS[0][1]] == ["7.0", "4.1", "4.0", "3.6", "3.3", "3.1", "3.0"]
assert [f"{x:.1f}" for x in ROWS[1][1]] == ["5.8", "5.7", "5.7", "5.7", "5.4", "5.1", "4.9"], ROWS
assert mixture(100) > 5.0 > mixture(110) and water(130) > 3.0


@figure("p2-09-opening", size=(FULL, 2.35), kind="drawing",
        alt="Two rows of seven cups after 0, 1, 2, 10, 40, 80 and 130 drops of vinegar. In the row with water the first "
            "cup is violet, and all others are pink, with a pH from 4.1 down to 3.0. In the row with the mixture six cups "
            "stay violet while the pH falls from 5.8 to 5.1, and only the last cup is pink, at pH 4.9.")
def opening(c):
    w, step = 0.95, 1.62
    for k, n in enumerate(DROPS):
        x = k * step
        c.text((x + w / 2, 5.0), f"{n}\\strut")
        for (_, values), y in zip(ROWS, (2.65, 0.0), strict=True):
            juice(c, x, y, w, 1.45, juice_colour(values[k]))
            c.text((x + w / 2, y - 0.32), f"pH {values[k]:.1f}\\strut", color="muted")
    c.text((-0.55, 5.0), "drops", pos="left", gap=0)
    for (words, _), y in zip(ROWS, (3.3, 0.65), strict=True):
        c.text((-0.55, y), words, pos="left", gap=0)
    c.view(-2.4, 6 * step + w + 0.35, -0.6, 5.3)
