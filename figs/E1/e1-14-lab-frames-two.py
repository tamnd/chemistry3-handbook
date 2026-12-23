"""E1, Chapter 14, fig:day-frames-two. Frames 5 to 8 of the lab: one cup from the sample to the count."""

from _e1 import page
from _e1_14 import BLUE, IODINE, JUICE, STEEL, box, cup, drop, say, syringe

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("e1-14-lab-frames-two", size=(FULL, 2.45), kind="drawing",
        alt="Four frames. 5: syringe J gives 5.0 mL of juice and syringe W 15 mL of water to a cup. 6: drops of starch water fall from a spoon. 7: iodine falls drop by drop from "
            "syringe I, and a small blue cloud forms. 8: the whole cup is blue, and a table has the count.")
def frames_two(c):
    page(c, FULL, 2.45)
    under = (("juice and water", "the sample"), ("10 drops", "starch water"), ("swirl and count", "iodine"), ("20 seconds", "the blue stays"))
    thin = "#F9DE92"
    for k, (a, b) in enumerate(under):
        x = 1.68 + 3.367 * k
        box(c, x - 1.58, 1.15, x + 1.58, 6.1, fill="#F8FAFC", width=0.8)
        say(c, x - 1.3, 5.75, str(k + 5))
        say(c, x, 0.75, a)
        say(c, x, 0.28, b, "muted")
        c.path([(x - 1.3, 1.25), (x + 1.3, 1.25), (x + 1.3, 1.4), (x - 1.3, 1.4)], closed=True, color="muted", width=0.6, fill="white")
        cup(c, x, 1.4, 1.9, 1.7, 0.55, (thin, thin, thin, tint(BLUE, 0.35))[k])
    x = 1.68
    for u, r, letter, fill in ((-0.5, 0.16, "J", JUICE), (0.45, 0.2, "W", tint("#0284C7", 0.75))):
        syringe(c, x + u, 3.4, 1.15, r, 0.55, fill, letter)
        drop(c, x + u, 2.75, 0.08, fill)
    x += 3.367
    c.path([(x - 0.3, 4.05), (x - 0.05, 3.85), (x + 0.25, 3.95), (x + 0.35, 4.15), (x + 0.05, 4.2)], closed=True, color="ink", width=0.8, fill=STEEL)
    c.segment((x + 0.32, 4.1), (x + 1.35, 4.75), color="ink", width=2.0)
    for v in (3.35, 2.75):
        drop(c, x - 0.2, v, 0.08, "#D7DDE2")
    x += 3.367
    for u, v, r in ((0, 2.0, 0.27), (0.25, 1.85, 0.18), (-0.24, 1.9, 0.16)):
        c.circle((x + u, v), r, color=None, fill=tint(BLUE, 0.3))
    drop(c, x, 2.95, 0.09, IODINE)
    syringe(c, x, 3.45, 1.2, 0.19, 0.55, IODINE, "I")
    x += 3.367
    box(c, x - 1.05, 3.75, x + 1.05, 5.35, width=0.9)
    c.segment((x - 1.05, 4.8), (x + 1.05, 4.8), color="ink", width=0.7)
    c.segment((x, 3.75), (x, 5.35), color="ink", width=0.7)
    for u, v, words in ((-0.52, 5.07, "cup"), (0.52, 5.07, "drops"), (-0.52, 4.27, "4"), (0.52, 4.27, "34")):
        say(c, x + u, v, words)
