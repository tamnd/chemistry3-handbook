"""O2, Chapter 3, fig:imi-opening. From a star to one molecule of retinal. The eye and the rod are drawn by hand and not to scale; the dye comes
from the records retinal and retinal-11-cis."""

from _o2_03 import FILL, FULL, IN, card, dye, figure, general, math, page, tint, wavy, words

H = 3.0
NIGHT, STAR, SKIN, RED = "#0B1B3A", "#FDE68A", "#CBD5E1", "#C2410C"


@figure("o2-03-opening-star-and-eye", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left a dark sky with one faint star. A dashed line of light goes from it to the right, through the lens of an eye that is cut open, to "
            "the back of the eye. From there two thin lines open to a rod cell with many thin discs. Below, a card shows one molecule from a disc: "
            "bent retinal, and at its end the double bond between carbon and nitrogen in colour, with a wavy line to the protein.")
def opening(c):
    page(c, FULL, H)
    # the night
    card(c, 0.15, 3.3, 4.1, 7.45, NIGHT, NIGHT)
    star = (1.2, 6.45)
    for k in range(4):
        u = math.radians(45 * k)
        v = 0.2 if k % 2 == 0 else 0.1
        c.segment((star[0] - v * math.cos(u), star[1] - v * math.sin(u)), (star[0] + v * math.cos(u), star[1] + v * math.sin(u)), color=STAR, width=1.0)
    words(c, 2.1, 3.75, "a faint star", "white")
    # the eye
    e, r = (7.0, 5.4), 1.6
    back = (e[0] + 1.47, e[1] - 0.45)
    c.circle(e, r, fill="white", color="muted", width=1.6)
    c.circle((e[0] - 1.13, e[1]), 0.42, fill=tint("accent", 0.8), color="accent", width=0.9)
    arc = [(e[0] + 1.5 * math.cos(math.radians(t)), e[1] + 1.5 * math.sin(math.radians(t))) for t in range(-75, 76, 5)]
    c.path(arc, color=RED, width=2.4)
    c.segment(star, (e[0] - 1.13, e[1] + 0.02), color="#CA8A04", width=1.1, dash="dashed")
    c.segment((e[0] - 1.13, e[1] + 0.02), back, color="#CA8A04", width=1.1, dash="dashed")
    words(c, e[0], e[1] + 1.88, "your eye")
    # one rod
    x0, x1, y0, y1 = 10.2, 12.9, 5.15, 5.75
    c.segment(back, (x0, y1 + 0.12), color="muted", width=0.7)
    c.segment(back, (x0, y0 - 0.12), color="muted", width=0.7)
    card(c, x0, y0, x1, y1, RED, tint(RED, 0.88), 1.0, 0.25)
    n = 17
    for k in range(n):
        x = x0 + 0.3 + (x1 - x0 - 0.6) * k / (n - 1)
        c.segment((x, y0 + 0.1), (x, y1 - 0.1), color=RED, width=0.9)
    words(c, (x0 + x1) / 2, y1 + 0.35, "a rod cell, with discs")
    # one molecule
    p = (x0 + 0.3 + (x1 - x0 - 0.6) * 0.5, y0)
    box = (6.0, 0.15, 13.2, 3.1)
    c.segment(p, (box[0] + 0.1, box[3]), color="muted", width=0.7)
    c.segment(p, (box[2] - 0.1, box[3]), color="muted", width=0.7)
    card(c, *box, "muted", "white")
    d, at = general(c, dye(True, "NH"), 9.35, 1.68, names={22: ""}, bond=0.5, middle=True)
    c.segment(tuple(at(18)), tuple(at(19)), color=tint(IN, 0.55), width=13, layer=FILL)
    v = at(22) - at(19)
    wavy(c, at(22), math.degrees(math.atan2(v[1], v[0])), 0.9, waves=3)
    words(c, 6.25, 0.5, "retinal", "ink", "right")
    words(c, 12.0, 2.0, "to the protein")
