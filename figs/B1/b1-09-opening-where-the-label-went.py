"""B1, Chapter 9, fig:inh-opening. A labelled aspirin meets an enzyme: where the label is afterwards, and what it means."""

import math

from _b1 import blob, page
from _b1_08 import say
from _b1_09 import BRAKE, star
from _b1_10 import arrow
from chb.figlib import FULL, figure

RING = "#9CA3AF"


def hexagon(c, x, y, r=0.42):
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], fill="#E5E7EB", color="#4B5563", width=1.1)


def piece(c, x, y, r=0.24):
    c.circle((x, y), r, n=40, fill=BRAKE, color="white", width=0.6)


def aspirin(c, x, y, at):
    c.segment((x - 0.4, y), (x + 0.75, y), color="ink", width=1.4)
    hexagon(c, x - 0.35, y)
    piece(c, x + 0.75, y)
    if at == "piece":
        star(c, x + 0.75, y)
    if at == "ring":
        star(c, x - 0.35, y)


@figure("b1-09-opening-where-the-label-went", size=(FULL, 2.9), kind="drawing",
        alt="Three columns. In each a molecule of aspirin, a grey six-sided ring with an orange piece, stands above a round green protein. Left, a yellow star is on the orange piece, and afterwards the protein "
            "has the star. Middle, the star is on the ring, and afterwards the protein has none and the star is in the water. Right, no star: the orange piece is tied to the protein and the ring swims away.")
def draw(c):
    page(c, FULL, 2.9)
    for k, (head, foot) in enumerate((("label on the small piece", "label on the protein"), ("label on the ring", "no label on the protein"), ("what this means", "only the piece has moved"))):
        x = 2.25 + 4.48 * k
        say(c, (x, 6.95), head, "center", "ink")
        aspirin(c, x - 0.15, 5.95, ("piece", "ring", None)[k])
        arrow(c, (x, 5.2), (x, 4.35), "muted", 1.2)
        px, py = x - 0.55, 2.55
        blob(c, px, py, 1.15, seed=4)
        say(c, (px, py), "enzyme", "center", "#0F6868")
        if k == 0:
            star(c, px + 1.25, py + 0.55, 0.2)
        if k == 1:
            star(c, px + 2.05, py + 0.95, 0.2)
        if k == 2:
            c.segment((px + 0.9, py + 0.35), (px + 1.35, py + 0.6), color="ink", width=1.4)
            piece(c, px + 1.42, py + 0.64)
            hexagon(c, px + 2.05, py - 0.6)
        say(c, (x, 0.75), foot, "center", "mutedtext")
        if k:
            c.segment((x - 2.24, 0.5), (x - 2.24, 7.1), color="light", width=0.8)
