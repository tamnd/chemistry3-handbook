"""T3, Chapter 3, fig:cta-wrong-one-number. One process with four labels."""

from _t3 import GREY, arrow, page, says, tint, words
from _t3_03 import RAW, batch

from chb.figlib import figure

AE, Y = 0.48, 0.95
assert abs(1 / (AE * Y) - RAW) < 0.01


@figure("t3-03-error-one-number-tells-all", size=(5.3, 2.7), kind="drawing",
        alt="A box in the middle, one batch. Four labels round it: yield 95 percent, atom economy 48 percent, E of 1.2 without solvent and water, PMI of 41.2 with everything.")
def labels(c):
    page(c, 5.3, 2.7)
    x, y = 6.73, 3.7
    c.rounded_rect(x - 1.4, y - 0.6, x + 1.4, y + 0.6, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
    words(c, x, y, "one batch")
    for lx, ly, big, small in ((2.4, 5.4, f"yield {100 * Y:.0f}\\%", "of what was promised"), (11.0, 5.4, f"atom economy {100 * AE:.0f}\\%", "of the reagents, on paper"),
                               (2.4, 2.0, f"E = {batch(False, False):.1f}", "without solvent and water"), (11.0, 2.0, f"PMI = {batch(back=0) + 1:.1f}", "with everything that comes in")):
        c.rounded_rect(lx - 2.15, ly - 0.6, lx + 2.15, ly + 0.6, 0.08, color=GREY, width=0.8)
        words(c, lx, ly + 0.22, big)
        words(c, lx, ly - 0.25, small, size="small", colour="mutedtext")
        s, t = (1 if lx > x else -1), (1 if ly > y else -1)
        c.segment((lx - s * 2.15, ly - t * 0.3), (x + s * 1.4, y + t * 0.35), color=GREY, width=0.7)
    says(c, 13.2, 0.35, "our round numbers")
