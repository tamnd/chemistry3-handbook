"""T3, Chapter 10, fig:lca-round. The still picture of the moving figure with the loop, after two rounds."""

from _t3 import ENERGY, GREY, MASS, ROUND, arrow, box, page, says, tint, words
from _t3_10 import KWH, LOOP, STEEL, rounds

from chb.figlib import figure


@figure("t3-10-lca-round-and-round", size=(5.3, 3.3), kind="drawing",
        alt="A workshop in the middle asks for 4.0 kilowatt hours from a power station and 0.50 kilograms of steel from a steel works. Violet arrows run between the power station and the steel works, because each needs the other. Below, a bar of the electricity after two rounds: 4.00, then 1.40, then 0.22, together 5.62 kilowatt hours, and a mark at the end at 5.68.")
def fig(c):
    page(c, 5.3, 3.3)
    box(c, 2.3, 6.9, 3.4, 1.0, "power station", strong=True)
    box(c, 11.1, 6.9, 3.4, 1.0, "steel works", strong=True)
    box(c, 6.7, 4.6, 3.0, 0.9, "workshop")
    arrow(c, [(4.05, 7.15), (9.35, 7.15)], "round")
    arrow(c, [(9.35, 6.65), (4.05, 6.65)], "round")
    words(c, 6.7, 7.45, "2.0 kWh for 1 kg of steel", colour=ROUND)
    words(c, 6.7, 6.3, "0.010 kg of steel for 1 kWh", colour=ROUND)
    arrow(c, [(2.3, 6.35), (2.3, 4.6), (5.15, 4.6)], "mass", ENERGY)
    arrow(c, [(11.1, 6.35), (11.1, 4.6), (8.25, 4.6)])
    words(c, 3.6, 4.9, f"{KWH:.1f} kWh")
    words(c, 9.8, 4.9, f"{STEEL:.2f} kg")
    x0, k, y = 0.5, 12.2 / 6, 2.3
    words(c, x0, 3.35, "electricity that is made for one product, round by round", pos="right")
    last, x = 0.0, x0
    for n in range(3):
        e = rounds(n)[0]
        w = (e - last) * k
        c.polygon([(x, y), (x + w, y), (x + w, y + 0.65), (x, y + 0.65)], fill=tint(ENERGY if n == 0 else ROUND, 0.6 + 0.12 * n), color=ENERGY if n == 0 else ROUND, width=0.8)
        if n < 2:
            words(c, x + w / 2, y + 0.33, ("start " if n == 0 else "") + f"{e - last:.2f}")
        x, last = x + w, e
    end = x0 + LOOP[0] * k
    c.segment((end, y - 0.15), (end, y + 0.8), width=1.4)
    words(c, end, y - 0.4, f"{LOOP[0]:.2f}")
    words(c, 0.5, 1.35, f"after 2 rounds: {rounds(2)[0]:.2f} kWh and {rounds(2)[1]:.3f} kg of steel", pos="right")
    says(c, 13.2, 0.45, "our round numbers")
