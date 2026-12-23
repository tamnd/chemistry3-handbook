"""E1, Chapter 8, fig:lau-bleach-views. The bleach in three views: the thread, the broken row, and the formulas."""

from _e1 import page, tint
from _e1_08 import STRUT, TEA, polyene, stain

from chb.figlib import FILL, FULL, figure

COLOURS = "real"


@figure("e1-08-bleach-three-views", size=(FULL, 2.3), kind="three-views",
        alt="What you see: a cloth with a brown stain, then the same cloth without it. What the particles do: a double bond in a row of four becomes a single bond "
            "with two OH groups. What the symbols say: R-CH=CH-R and hydrogen peroxide give R-CH(OH)-CH(OH)-R.")
def bleach(c):
    page(c, FULL, 2.3)
    for x, t in ((1.9, "what you see"), (6.4, "what the particles do"), (11.3, "what the symbols say")):
        c.text((x, 5.5), STRUT + t)
    for y in (3.1, 0.75):
        c.path([(0.6, y), (3.2, y), (3.2, y + 1.75), (0.6, y + 1.75)], closed=True, color="muted", width=0.8, fill="#FBFAF5", layer=FILL)
        for k in range(1, 9):
            c.segment((0.6 + 0.29 * k, y), (0.6 + 0.29 * k, y + 1.75), color=tint("#6B7280", 0.6), width=0.4)
        for k in range(1, 6):
            c.segment((0.6, y + 0.29 * k), (3.2, y + 0.29 * k), color=tint("#6B7280", 0.6), width=0.4)
    stain(c, (1.9, 3.97), 0.55, TEA, seed=4, k=0.45)
    polyene(c, (4.85, 4.0), 4, step=0.46, rise=0.14)
    polyene(c, (4.85, 1.65), 4, step=0.46, rise=0.14, out=(2,))
    for x in (1.9, 6.45, 11.3):
        c.arrow((x, 3.0), (x, 2.62), width=1.1)
    c.label((11.3, 4.35), r"\mathrm{R{-}CH{=}CH{-}R}", pos="center")
    c.label((11.3, 3.6), r"+\;\mathrm{H_2O_2}", pos="center")
    c.label((11.3, 1.7), r"\mathrm{R{-}CH(OH){-}CH(OH){-}R}", pos="center")
    c.text((1.9, 0.3), STRUT + "the cotton stays")
    c.text((6.45, 0.3), STRUT + "one bond is out of the row")
    c.text((11.3, 0.3), STRUT + "all atoms are still there")
