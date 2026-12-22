"""F2, Chapter 4, fig:wei-water-on-the-pan. A pipette is tested: a dry glass on the balance, the water of the pipette, and the glass again."""

from _f2_04 import WATER, scale, tint
from _f2_04_judge import volume
from _f2_04_pipette import outline, pipette

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert abs(73.13 - 48.20 - 24.93) < 1e-9 and round(volume(24.93, 22), 2) == 25.01


def vessel(c, x, y, water=0.0):
    w, h = 4.4, 5.2
    if water:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + water), (x - w / 2, y + water)], fill=tint(WATER, 0.65), color=None)
        c.segment((x - w / 2, y + water), (x + w / 2, y + water), color=WATER, width=0.9)
    c.path([(x - w / 2 - 0.25, y + h), (x - w / 2, y + h - 0.25), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.1)


@figure("f2-04-water-on-the-pan", size=(FULL, 2.5), panels=3, kind="apparatus",
        alt="A test in three steps. A: a dry glass stands on a balance, which shows 48.20 grams. B: a pipette lets its water run down the wall of the glass, "
            "and a thermometer in the water supply shows 22 degrees. C: the glass with the water shows 73.13 grams.")
def water_on_the_pan(a, b, d):
    for c, words, cap in ((a, "48.20 g", "the dry glass"), (b, "", "the water of the ring"), (d, "73.13 g", "the glass again")):
        c.view(-7.5, 8.5, -0.6, 17)
        c.caption = cap
        if words:
            top = scale(c, 0, 0, words, w=8.4, h=2.3)
            vessel(c, 0, top + 0.02, 1.64 if c is d else 0)
    vessel(b, -2.6, 0, 1.3)
    pipette(b, (-0.72, 2.0), level=9.0, low=0.0, mark=0, shape=outline(low=4.2, body=4.6, high=6.5), lean=0)
    vessel(b, 4.4, 0, 3.4)
    ch.glass.thermometer(b, (4.4, 0.8), length=8.5, reading=0.5)
    b.text((4.9, 7.6), "22 °C", pos="right", gap=2)
