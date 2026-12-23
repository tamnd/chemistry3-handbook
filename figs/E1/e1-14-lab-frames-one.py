"""E1, Chapter 14, fig:day-frames-one. Frames 1 to 4 of the lab: the four liquids."""

from _e1 import page
from _e1_14 import CLEAR, IODINE, JUICE, STEEL, box, cup, drop, half, jar, say, scale, syringe

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("e1-14-lab-frames-one", size=(FULL, 2.45), kind="drawing",
        alt="Four frames. 1: a crushed tablet falls from a spoon into a cup with 200 g of water on a scale. 2: syringe V gives 5.0 mL to a jug with 245 g of water on a "
            "scale. 3: juice of half an orange runs through a strainer into a cup. 4: syringe I gives 4.5 mL of tincture to a jar with 40.5 mL of water.")
def frames_one(c):
    page(c, FULL, 2.45)
    under = (("1 tablet in 200 g", "strong vitamin C"), ("5.0 mL in 245 g", "the standard"), ("no pulp", "the juice"), ("4.5 mL in 40.5 mL", "the iodine stock"))
    for k, (a, b) in enumerate(under):
        x = 1.68 + 3.367 * k
        box(c, x - 1.58, 1.15, x + 1.58, 6.1, fill="#F8FAFC", width=0.8)
        say(c, x - 1.3, 5.75, str(k + 1))
        say(c, x, 0.75, a)
        say(c, x, 0.28, b, "muted")
    x = 1.68
    top = scale(c, x, 1.3, 2.4, "200 g")
    cup(c, x, top, 1.6, 1.6, 0.62, "#FBF6DC")
    c.path([(x - 0.15, 4.55), (x + 0.2, 4.35), (x + 0.45, 4.55), (x + 0.35, 4.75), (x, 4.8)], closed=True, color="ink", width=0.8, fill=STEEL)
    c.segment((x + 0.4, 4.65), (x + 1.35, 5.3), color="ink", width=2.0)
    for u, v in ((-0.05, 4.2), (0.1, 3.95), (-0.12, 3.8), (0.08, 3.6)):
        c.circle((x + u, v), 0.05, color="ink", width=0.4, fill="white")
    x += 3.367
    top = scale(c, x, 1.3, 2.4, "245 g")
    cup(c, x, top, 1.8, 1.6, 0.7, CLEAR)
    c.path([(x + 0.8, top + 1.3), (x + 1.15, top + 1.2), (x + 1.1, top + 0.45), (x + 0.75, top + 0.3)], color="ink", width=1.4)
    drop(c, x, 3.85, 0.08, "#F0E3A0")
    syringe(c, x, 4.15, 0.95, 0.17, 0.5, "#FBF3D0", "V")
    x += 3.367
    top = cup(c, x, 1.4, 1.6, 1.7, 0.5, JUICE)
    c.path([(x - 0.75, 3.5), (x - 0.55, 3.15), (x, 3.0), (x + 0.55, 3.15), (x + 0.75, 3.5)], closed=True, color="ink", width=1.0, fill="#E5E7EB")
    for u in (-0.4, -0.13, 0.13, 0.4):
        c.segment((x + u, 3.1), (x + u, 3.5), color="ink", width=0.5)
    c.segment((x + 0.75, 3.5), (x + 1.4, 3.6), color="ink", width=1.8)
    half(c, (x, 4.65), 0.5)
    for v in (3.75, 2.55):
        drop(c, x, v, 0.09, JUICE)
    x += 3.367
    jar(c, x, 1.4, 1.5, 1.7, 0.6, tint(IODINE, 0.25), lid=False)
    drop(c, x, 3.3, 0.09, IODINE)
    syringe(c, x, 3.65, 1.15, 0.19, 0.5, IODINE, "I")
    c.rounded_rect(x + 0.6, 3.2, x + 1.5, 3.42, 0.05, color="ink", width=0.8, fill=STEEL)
    say(c, x + 1.05, 3.7, "lid")
