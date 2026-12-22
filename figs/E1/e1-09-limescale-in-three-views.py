"""E1, Chapter 9, fig:scl-three-views. Limescale as the eye, the ions and the page have it."""

from _e1 import page
from _e1_09 import crystal

from chb.figlib import FULL, figure, photo
from chb.figlib import chem as ch

assert ch.atoms_of("CaCO3") == {"Ca": 1, "C": 1, "O": 3}


@figure("e1-09-limescale-in-three-views", size=(FULL, 2.2), kind="three-views",
        alt="What you see: pale layers and flakes on the floor of a kettle. What the particles do: calcium ions and carbonate ions sit side "
            "by side in turn, in rows, each plus beside a minus. What the symbols say: one calcium ion and one carbonate ion are one "
            "CaCO3, a solid.")
def three_views(c):
    page(c, FULL, 2.14)
    for x, words in ((2.3, "what you see"), (6.8, "what the particles do"), (10.9, "what the symbols say")):
        c.text((x, 5.12), words)
    photo.show(c, photo.read("photos/kettle-crust"), 4.4, (0.1, 4.6))
    crystal(c, 5.15, 0.95, 6, 5)
    c.text((7.0, 0.2), "not to scale, drawn flat", color="mutedtext")
    c.label((10.9, 3.2), r"\mathrm{Ca^{2+} + CO_3^{2-}}", pos="center")
    c.arrow((10.9, 2.85), (10.9, 1.95), width=1.2)
    c.label((10.9, 1.55), r"\mathrm{CaCO_3(s)}", pos="center")
