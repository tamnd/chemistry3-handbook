"""E1, Chapter 2, fig:hai-views. The three views: foam on a head, balls with fat at a hair, and the formula of lauryl sulfate."""

from _e1 import FAT, MINUS, SOLID, TAIL, surfactant, water
from _e1_02 import FILL, HAIR, SKIN, STRUT, ellipse, ground, tint
from _e1_tails import coat

from _e1_01 import foam
from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("e1-02-shampoo-in-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of a shampoo. What you see: a head from behind with foam on its hair. What the particles do: a drop of fat with a coat of surfactant "
            "leaves the scales of a hair. What the symbols say: the formula of lauryl sulfate with a tail and a head that carries a minus.")
def shampoo_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.path([(1.6, 0.9), (2.2, 2.2), (3.9, 2.7), (3.9, 3.6), (6.1, 3.6), (6.1, 2.7), (7.8, 2.2), (8.4, 0.9)], closed=True, color="ink", width=1.0, fill=SKIN, layer=FILL)
    for s in (1, -1):
        see.path(ellipse((5 + 2.05 * s, 4.7), 0.35, 0.6), closed=True, color="ink", width=0.9, fill=SKIN, layer=FILL)
    see.path(ellipse((5, 5.1), 2.0, 2.5), closed=True, color="ink", width=1.0, fill=HAIR, layer=FILL)
    for k in range(7):
        x = 3.6 + 0.45 * k
        see.path([(x, 3.2 + 0.18 * abs(k - 3)), (x + 0.1 * (k - 3) * -1, 4.6)], color="#5F3D1B", width=0.8)
    foam(see, 3.3, 6.7, 5.4, 7.6, 0.42, 1)
    foam(see, 3.9, 6.2, 7.2, 8.3, 0.36, 5)
    water(do, 0, 0, 10, 9, skin=False)
    ground(do, 0, 10, 0, 1.7, step=2.0, lift=0.45, plate=0.4)
    coat(do, (5.6, 5.6), 1.7, 12, length=1.15, r=0.42, bend=12)
    do.arrow((5.0, 2.5), (5.25, 3.2), color="muted", width=1.2)
    for p, a in (((1.4, 4.0), 95), ((2.0, 8.0), 250), ((9.0, 3.4), 100)):
        surfactant(do, p, a, length=1.5, r=0.42, bend=10)
    symbols.rounded_rect(0.6, 4.2, 5.75, 6.2, 0.3, color=None, fill=tint(FAT, 0.78), layer=FILL)
    symbols.rounded_rect(5.95, 4.2, 9.4, 6.2, 0.3, color=None, fill=tint(MINUS, 0.82), layer=FILL)
    symbols.label((3.2, 5.2), r"\mathrm{C_{12}H_{25}}", pos="center")
    symbols.label((7.65, 5.2), r"\mathrm{OSO_3^-}", pos="center", color=MINUS)
    symbols.text((3.2, 3.5), STRUT + "tail", color=TAIL)
    symbols.text((3.2, 2.5), STRUT + "in the fat")
    symbols.text((7.65, 3.5), STRUT + "head", color=MINUS)
    symbols.text((7.65, 2.5), STRUT + "in water")
    assert SOLID
