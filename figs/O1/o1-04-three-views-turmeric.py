"""O1, Chapter 4, fig:psh-three-views. The dye of turmeric with its proton and without it, in three views."""

from _o1_04 import RED, YELLOW, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LEFT, RIGHT = {"C21H20O6": 1, "OH-": 1}, {"C21H19O6-": 1, "H2O": 1}
PLACES = [(1.6, 3.9, 3.6, 3.9), (5.2, 2.5, 7.7, 2.5), (2.6, 1.0, 5.2, 1.0)]    # a molecule of the dye, and its partner


def dye(c, x, y, proton):
    """A molecule of the dye as a long tile, 21 carbon atoms in one shape. The white ball is the proton that can go."""
    c.rounded_rect(x - 0.95, y - 0.3, x + 0.55, y + 0.3, 0.28, fill=YELLOW if proton else RED, color="ink", width=0.6)
    if proton:
        c.circle((x + 0.76, y), 0.24, fill="white", color="ink", width=0.7)
    else:
        c.text((x + 0.85, y + 0.28), "$-$")


def oxygen(c, x, y, water):
    for dx, dy in ((-0.3, 0.2), (0.3, 0.2))[: 2 if water else 1]:
        c.circle((x + dx, y + dy), 0.2, fill="white", color="ink", width=0.6)
    c.circle((x, y), 0.28, fill="#D9534F", color="ink", width=0.6)
    if not water:
        c.text((x + 0.42, y + 0.3), "$-$")


@figure("o1-04-three-views-turmeric", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of the red colour. What you see: a yellow strip with a red field where the soap was. What the particles do: "
            "above, three yellow molecules of the dye with a proton each and three hydroxide ions; below, three red ions of the "
            "dye with no proton there and three water molecules. What the symbols say: the dye, HX, and OH minus become the ion X "
            "minus and H2O.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved(LEFT, RIGHT)
    see.rounded_rect(0.9, 3.2, 9.1, 7.4, 0.15, fill=tint(YELLOW, 0.25), color="muted", width=0.8)
    see.circle((5.0, 5.3), 1.45, fill=RED, color=None)
    see.text((5.0, 2.2), "soap water on turmeric")
    do.segment((0.3, 5.0), (9.7, 5.0), color="muted", width=0.6)
    for x, y, u, v in PLACES:
        dye(do, x, y + 5.0, True)
        oxygen(do, u, v + 5.0, False)
        dye(do, x, y, False)
        oxygen(do, u, v, True)
    symbols.label((5, 7.7), r"\mathrm{HX}\;+\;\mathrm{OH^-}", pos="center")
    symbols.path([(5, 6.5), (5, 4.6)], width=0.9, arrow="->")
    symbols.label((5, 3.4), r"\mathrm{X^-}\;+\;\mathrm{H_2O}", pos="center")
    symbols.text((5, 1.7), "HX is the dye")
