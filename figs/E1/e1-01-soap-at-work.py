"""E1, Chapter 1, fig:soa-soap-at-work. The three views: a plate at the sink, a drop of fat in its coat, and the formula with its two ends."""

from _e1 import FAT, MINUS, TAIL, water
from _e1_01 import CREAM, STRUT, ellipse, foam, tint
from _e1_tails import coat

from chb.figlib import FILL, FULL, figure
from chb.figlib import chem as ch


@figure("e1-01-soap-at-work", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of soap at work. What you see: a plate with fat on its left half, a sponge with foam, and a clean right half. What the "
            "particles do: a drop of fat in water with a coat of soap, heads in the water and tails in the fat. What the symbols say: the formula of the "
            "stearate ion in two parts, a tail for the fat and a head with a minus for the water.")
def soap_at_work(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    p = (5, 4.5)
    see.circle(p, 3.7, color="ink", width=1.0, fill="#F7F8FA", layer=FILL)
    see.circle(p, 2.75, color="muted", width=0.7, fill="white", layer=FILL)
    see.path(ellipse(p, 2.6, 2.6, a0=95, a1=265), closed=True, color=FAT, width=0.5, fill=CREAM, layer=FILL)
    see.rounded_rect(4.1, 2.9, 6.1, 6.2, 0.35, color="ink", width=0.9, fill="#FDE68A")
    for x, y in ((4.6, 3.5), (5.5, 4.1), (4.7, 4.7), (5.6, 5.4), (5.0, 5.6), (5.3, 3.3)):
        see.circle((x, y), 0.14, color="#B45309", width=0.5)
    foam(see, 5.9, 7.6, 3.0, 5.8, 0.42, 1)
    see.text((2.0, 0.55), STRUT + "fat")
    see.arrow((2.1, 1.0), (3.2, 3.2), color="muted", width=0.8)
    see.text((7.6, 0.55), STRUT + "clean")
    see.arrow((7.5, 1.0), (6.7, 2.6), color="muted", width=0.8)
    water(do, 0, 0, 10, 9, skin=False)
    coat(do, (5, 4.5), 2.4, 14, length=1.6, r=0.46, bend=14)
    symbols.rounded_rect(0.6, 4.2, 5.75, 6.2, 0.3, color=None, fill=tint(FAT, 0.78), layer=FILL)
    symbols.rounded_rect(5.95, 4.2, 9.4, 6.2, 0.3, color=None, fill=tint(MINUS, 0.82), layer=FILL)
    symbols.label((3.2, 5.2), r"\mathrm{C_{17}H_{35}}", pos="center")
    symbols.label((7.65, 5.2), r"\mathrm{COO^-}", pos="center", color=MINUS)
    symbols.text((3.2, 3.5), STRUT + "tail", color=TAIL)
    symbols.text((3.2, 2.5), STRUT + "in the fat")
    symbols.text((7.65, 3.5), STRUT + "head", color=MINUS)
    symbols.text((7.65, 2.5), STRUT + "in water")
