"""T3, Chapter 3, fig:cta-four-numbers. The batch of the example, counted in four ways."""

from _t3 import GONE, GREY, WATER, page, says, tint, words
from _t3_03 import BACK, RAW, RINSE, SOLVENT, bar, batch

from chb.figlib import figure

ROWS = (("no solvent, no water", 0.0, 0.0), ("solvent that is lost", SOLVENT * (1 - BACK), 0.0), ("lost solvent and water", SOLVENT * (1 - BACK), RINSE), ("all solvent, all water", SOLVENT, RINSE))


@figure("t3-03-one-day-four-numbers", size=(5.3, 3.0), kind="graph",
        alt="Four bars for the same batch. Without solvent and water E is 1.2. With the solvent that is lost 2.6. With lost solvent and water 27.6. With all solvent and all water 40.2. Each bar is made of reagents, hatched, solvent, grey, and water, blue.")
def four(c):
    page(c, 5.3, 3.0)
    k = 7.0 / 41
    for i, (name, s, r) in enumerate(ROWS):
        y = 6.2 - 1.35 * i
        e = RAW - 1 + s + r
        assert min(abs(e - x) for x in (batch(False, False), batch(True, False), batch(), batch(back=0))) < 1e-9
        words(c, 0.2, y + 0.33, name, pos="right")
        x = 4.8
        bar(c, x, y, (RAW - 1) * k, 0.65, GONE, hatch=True)
        x += (RAW - 1) * k
        for m, ink in ((s, GREY), (r, WATER)):
            if m:
                c.polygon([(x, y), (x + m * k, y), (x + m * k, y + 0.65), (x, y + 0.65)], fill=tint(ink, 0.5), color=ink, width=0.7)
                if m > 10:
                    words(c, x + m * k / 2, y + 0.33, "solvent" if ink == GREY else "water")
                x += m * k
        words(c, x + 0.15, y + 0.33, f"{e:.1f}", pos="right")
    words(c, 4.8, 1.45, "hatched: reagents that do not become product", pos="right", colour=GONE)
    says(c, 13.2, 0.4, "our round numbers, for 1 kg of product")
