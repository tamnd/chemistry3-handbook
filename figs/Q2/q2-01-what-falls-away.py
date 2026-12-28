"""Q2, Chapter 1, fig:pln-falls-away. Six lost things and the chapter that brings each back."""
from _q2_01 import ETHANOL, FORCE, FULL, GOOD, HF, HYBRID, STRUT, WAVE, box, card, ethanol, figure, lines, molecule, page

THINGS = (("the rest of the push", "between electrons", 2, HF), ("the rest of", "the functions", 3, WAVE), ("the best place", "for each nucleus", 4, GOOD), ("motion and", "temperature", 6, FORCE),
          ("the other", "shapes", 7, HYBRID), ("the neighbours", "", 8, "#0E7490"))


@figure("q2-01-what-falls-away", size=(FULL, 2.9), kind="drawing",
        alt="In the middle one still molecule in a frame. Six coloured boxes in two rows around it with arrows that point back to it: the rest of the push between electrons, Chapter 2; "
            "the rest of the functions, Chapter 3; the best place for each nucleus, Chapter 4; motion and temperature, Chapter 6; the other shapes, Chapter 7; the neighbours, Chapter 8.")
def away(c):
    page(c, FULL, 2.9)
    card(c, 4.9, 2.95, 8.55, 4.35, color="ink", width=1.2)
    molecule(c, ETHANOL, turn=15, tilt=15, scale=0.42, at=(6.0, 3.65), xyz=ethanol())
    lines(c, 7.6, 3.86, "one still", "molecule")
    for i, (a, b, chapter, colour) in enumerate(THINGS):
        x, up = 2.3 + 4.43 * (i % 3), i < 3
        y = 5.95 if up else 1.35
        box(c, x - 1.95, y - 0.65, x + 1.95, y + 0.65, *((a, b) if b else (a,)), color=colour, k=0.88)
        c.text((x, y + (0.95 if up else -0.95)), STRUT + f"Chapter {chapter}", color=colour)
        tx = 6.72 + (x - 6.72) * 0.3
        c.arrow((x + (6.72 - x) * 0.2, y + (-0.75 if up else 0.75)), (tx, 4.45 if up else 2.85), color=colour, width=1.3)
