"""P5, Chapter 7, fig:ram-dances-twice. The four dances of carbon dioxide with two questions."""

from _p5 import RIGHT, SHAKE, STRUT, WRONG, page, tint
from _p5_07 import AGAINST, IN_STEP, dioxide

from chb.figlib import figure


@figure("p5-07-dances-of-co2-twice", size=(5.3, 3.0), kind="drawing",
        alt="A table with four rows. In step, 1285 and 1388: the charge does not swing, the cloud breathes, so Raman light. Against each other, 2349: the charge swings, the cloud does not breathe, so infrared light. The bend up and down, 667, and the bend to the front and back, 667: the charge swings, the cloud does not breathe, so infrared light.")
def twice(c):
    page(c, 5.3, 3.0)
    top = 6.55
    for x, words in ((2.0, "dance"), (5.35, "cm$^{-1}$"), (7.6, "charge swings?"), (10.05, "cloud breathes?"), (12.25, "shows in")):
        c.text((x, top + 0.45), STRUT + words, size="small", color="mutedtext")
    c.segment((0.3, top), (13.2, top), width=0.8)
    rows = (("in step", "1285, 1388", False), ("against each other", "2349", True), ("bend, up and down", "667", True), ("bend, front and back", "667", True))
    for k, (name, number, charge) in enumerate(rows):
        y = top - 0.8 - 1.55 * k
        if k % 2 == 0:
            c.polygon([(0.3, y - 0.76), (13.2, y - 0.76), (13.2, y + 0.76), (0.3, y + 0.76)], fill=tint("accent", 0.94), color=None)
        c.text((2.2, y - 0.53), STRUT + name, size="small")
        spots = dioxide(c, 2.2, y + 0.18, IN_STEP if k == 0 else AGAINST if k == 1 else (0, 0, 0), (-0.2, 0.26, -0.2) if k == 2 else None, size=1.0, r=0.2)
        if k == 3:
            for (x, h), front in zip(spots, (False, True, False), strict=True):
                c.circle((x, h + 0.42), 0.12, color=SHAKE, width=1.0)
                if front:
                    c.circle((x, h + 0.42), 0.035, color=SHAKE, fill=SHAKE, width=0.4)
                else:
                    for s in (-1, 1):
                        c.segment((x - 0.08, h + 0.42 - 0.08 * s), (x + 0.08, h + 0.42 + 0.08 * s), color=SHAKE, width=0.9)
        c.text((5.35, y), STRUT + number)
        for x, yes in ((7.6, charge), (10.05, not charge)):
            c.text((x, y), STRUT + ("yes" if yes else "no"), color=RIGHT if yes else WRONG)
        c.text((12.25, y), STRUT + ("infrared" if charge else "Raman"))
