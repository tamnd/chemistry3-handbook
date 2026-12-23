"""E1, Chapter 2, fig:hai-bottles. Shampoo and conditioner side by side: the sign of the head, the job, and what is left on the hair."""

from _e1 import FAT, MINUS, PLUS, page, surfactant, water
from _e1_02 import STRUT, ground, tint
from _e1_tails import coat, on_solid

from chb.figlib import FILL, FULL, figure


@figure("e1-02-why-one-bottle-or-two", size=(FULL, 2.3), kind="particles",
        alt="Two bottles with a picture of a hair beside each. Shampoo: heads with a minus carry a drop of fat away from the hair, and nothing of them stays. "
            "Conditioner: heads with a plus sit on the hair with their tails outside, and they stay.")
def two_bottles(c):
    page(c, FULL, 2.3)
    for k, (name, colour, charge, lines) in enumerate((("Shampoo", MINUS, -1, ("minus on the head", "fat goes off")), ("Conditioner", PLUS, 1, ("plus on the head", "a coat stays on")))):
        x = 0.15 + 6.85 * k
        c.rounded_rect(x + 0.42, 4.75, x + 1.28, 5.3, 0.08, color="ink", width=0.8, fill=tint(colour, 0.5), layer=FILL)
        c.rounded_rect(x, 1.55, x + 1.7, 4.75, 0.25, color="ink", width=1.0, fill=tint(colour, 0.82), layer=FILL)
        surfactant(c, (x + 0.85, 2.45), 90, charge=charge, length=1.25, r=0.26, bend=4)
        x0, x1 = x + 2.05, x + 6.3
        water(c, x0, 1.55, x1, 5.3, skin=False)
        ground(c, x0, x1, 1.6, 2.15, step=1.06, lift=0.09, plate=0.1)
        if charge < 0:
            coat(c, (x0 + 2.3, 4.0), 0.55, 9, length=0.45, r=0.14, bend=10)
            c.arrow((x0 + 1.75, 2.6), (x0 + 1.95, 3.1), color="ink", width=1.2)
            c.arrow((x0 + 3.25, 4.15), (x0 + 4.0, 4.55), color="ink", width=1.2)
        else:
            on_solid(c, x0 + 0.05, x1 - 0.05, 2.26, 11, length=0.85, r=0.15, bend=8)
        c.text((x + 0.85, 1.12), STRUT + name, color=colour)
        c.text(((x0 + x1) / 2, 1.12), STRUT + lines[0])
        c.text(((x0 + x1) / 2, 0.62), STRUT + lines[1])
    assert FAT
