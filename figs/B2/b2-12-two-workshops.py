"""B2, Chapter 12: the two workshops."""

from _b2_12 import ELECTRON, LEAF, PHOSPHATE, SUN, adp, arrow, atp, bow, lines, page, panel, photon, tray, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-12-two-workshops", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two boxes. Light and water go into the left one, the light workshop, and oxygen comes out. Carbon dioxide goes into the right one, the carbon workshop, and sugar "
            "comes out. Between them full ATP and NADPH go to the right, and ADP and NADP plus come back to the left.")
def workshops(c):
    page(c, FULL, H)
    panel(c, 1.6, 1.2, 4.7, 5.6, SUN, 0.9, 1.3)
    panel(c, 8.9, 1.2, 12.0, 5.6, LEAF, 0.9, 1.3)
    lines(c, 3.15, 3.4, ["light", "workshop"])
    lines(c, 10.45, 3.4, ["carbon", "workshop"])
    words(c, 3.15, 1.55, "in the wall", "mutedtext")
    words(c, 10.45, 1.55, "in the stroma", "mutedtext")
    photon(c, (0.35, 6.3), (1.75, 5.0), SUN)
    words(c, 0.75, 5.35, "light", SUN)
    arrow(c, (0.35, 3.4), (1.5, 3.4), width=1.6)
    words(c, 0.75, 3.75, "H₂O")
    arrow(c, (1.5, 2.0), (0.35, 2.0), width=1.6)
    words(c, 0.75, 2.35, "O₂")
    arrow(c, (13.25, 3.4), (12.1, 3.4), width=1.6)
    words(c, 12.75, 3.75, "CO₂")
    arrow(c, (12.1, 2.0), (13.25, 2.0), width=1.6)
    words(c, 12.75, 2.35, "sugar")
    bow(c, (4.8, 4.75), (8.8, 4.75), 0.6, ELECTRON, 1.6)
    bow(c, (8.8, 3.95), (4.8, 3.95), 0.25, ELECTRON, 1.0)
    tray(c, 5.9, 5.65, True, r=0.27, words="")
    words(c, 6.3, 5.75, "NADPH", pos="right")
    tray(c, 6.0, 4.25, False, r=0.27, words="")
    words(c, 6.4, 4.2, r"NADP⁺", pos="right")
    bow(c, (4.8, 2.35), (8.8, 2.35), 0.35, PHOSPHATE, 1.6)
    bow(c, (8.8, 1.75), (4.8, 1.75), 0.5, PHOSPHATE, 1.0)
    atp(c, 5.9, 3.0, 0.3, "")
    words(c, 6.35, 3.0, "ATP", pos="right")
    adp(c, 5.9, 0.75, 0.3, "")
    words(c, 6.35, 0.75, "ADP and phosphate", pos="right")
