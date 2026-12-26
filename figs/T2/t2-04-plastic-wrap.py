"""T2, Chapter 4, fig:mfx-plastic-wrap. Vapour through a thin plastic sheet: many molecules on the wet side, few and slow ones in the sheet."""

from _t2 import BACK, MARK, MOLECULES, STILL, WATER, hatch, page, words
from _t2_04 import ROOM, crowd_of, measure, random, rect

from chb.figlib import FULL, figure


@figure("t2-04-plastic-wrap", size=(FULL, 2.6), kind="drawing",
        alt="A plastic sheet between damp air on the left and dry air on the right. The damp air has many molecules of vapour. In "
            "the sheet there are fewer, and their arrows are short. On the right a single one comes out.")
def views(c):
    page(c, FULL, 2.6)
    rng = random.Random(8)
    rect(c, 0.6, 0.9, 5.2, 5.5, colour=None, fill=WATER, k=0.9, width=0, layer=BACK)
    hatch(c, 5.2, 0.9, 8.2, 5.5, step=0.4, k=0.9)
    rect(c, 8.2, 0.9, 12.8, 5.5, colour=None, fill=ROOM, k=0.94, width=0, layer=BACK)
    crowd_of(c, rng, 0.7, 1.0, 5.1, 5.4, 46, r=0.07, apart=0.25)
    for x, y in ((5.6, 4.7), (5.9, 3.2), (5.5, 1.7), (6.5, 2.4), (6.7, 4.1), (7.4, 3.3)):
        c.circle((x, y), 0.07, fill=MOLECULES, color=MOLECULES, width=0.3, layer=MARK)
        c.arrow((x + 0.1, y), (x + 0.45, y), color=MOLECULES, width=0.9)
    c.circle((9.4, 2.9), 0.07, fill=MOLECULES, color=MOLECULES, width=0.3, layer=MARK)
    c.arrow((9.5, 2.9), (11.4, 2.9), color=MOLECULES, width=0.9)
    words(c, 2.9, 5.95, "damp air in the bag")
    words(c, 6.7, 5.95, "the sheet", colour=STILL)
    words(c, 10.5, 5.95, "dry air outside")
    measure(c, (5.2, 0.6), (8.2, 0.6), "", colour="ink")
    words(c, 8.45, 0.4, "0.01 mm", pos="right")
    words(c, 0.6, 0.4, "a drawing, not to scale", pos="right", colour="mutedtext")
