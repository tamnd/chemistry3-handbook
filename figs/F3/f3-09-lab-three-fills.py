"""F3, Chapter 9, fig:fit-lab-three-fills. Three of the ten simulated fills: the syringe before the push, the display after it."""

from _f3_09_lab import CM, MASS, TURN, cup, scale, syringe

from chb.figlib import BACK, FULL, figure

SHOWN = [2, 5, 10]


@figure("f3-09-lab-three-fills", size=(FULL, 3.1), kind="apparatus",
        alt="Three times the same syringe, cup and kitchen scale. The syringe points down into the cup. Filled to 2 millilitres it gives "
            "1.73 grams, filled to 5 millilitres 4.77 grams, and filled to 10 millilitres 9.64 grams.")
def three_fills(c):
    c.segment((-4, 0), (24, 0), color="muted", width=0.8, layer=BACK)
    for i, k in enumerate(SHOWN):
        x = 10 * i
        scale(c, x, f"{MASS[k - 1]:.2f} g")
        cup(c, x, 0)
        syringe(c, x, 6.6, -1, k)
        c.text((x + 1.0, 6.6 + k * CM), f"{k} mL", pos="right", gap=3)
        c.text((x, -0.7), f"fill number {TURN.index(k) + 1}", pos="center")
