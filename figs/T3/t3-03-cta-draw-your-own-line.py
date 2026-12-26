"""T3, Chapter 3, fig:cta-draw-line. The still picture of the moving figure with the switches."""

from _t3 import GONE, GREY, ROUND, WATER, arrow, dotted_box, page, says, tint, words
from _t3_03 import BACK, RAW, RINSE, SOLVENT, bar, batch

from chb.figlib import figure


@figure("t3-03-cta-draw-your-own-line", size=(5.3, 3.3), kind="drawing",
        alt="A box for one batch. Reagents 2.2 kilograms, solvent 14 and water 25 go in, one kilogram of product leaves. A violet arrow brings 12.6 kilograms of solvent back. Below, a bar of the waste that counts: reagents 1.2, solvent 1.4 and water 25 kilograms, together E is 27.6 and PMI is 28.6.")
def own(c):
    page(c, 5.3, 3.3)
    x, y = 6.4, 5.6
    c.rounded_rect(x - 1.5, y - 0.75, x + 1.5, y + 0.75, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
    words(c, x, y, "one batch")
    dotted_box(c, x - 1.75, y - 1.0, x + 1.75, y + 1.0)
    for k, t in enumerate((f"reagents {RAW:.1f} kg", f"solvent {SOLVENT:.0f} kg", f"water {RINSE:.0f} kg")):
        yy = y + 0.5 - 0.5 * k
        arrow(c, [(x - 2.6, yy), (x - 1.5, yy)])
        words(c, x - 2.7, yy, t, pos="left")
    arrow(c, [(x + 1.5, y), (x + 2.7, y)])
    words(c, x + 2.8, y, "product 1 kg", pos="right")
    arrow(c, [(x + 1.1, y + 0.75), (x + 1.1, y + 1.55), (x - 1.1, y + 1.55), (x - 1.1, y + 0.75)], "round")
    words(c, x, y + 1.85, f"solvent back: {SOLVENT * BACK:.1f} kg", colour=ROUND)
    k, x0, yb = 12.4 / 41, 0.4, 2.3
    words(c, x0, yb + 1.0, "waste that counts, in kilograms", pos="right", colour=GONE)
    bar(c, x0, yb, (RAW - 1) * k, 0.6, GONE, hatch=True)
    x1 = x0 + (RAW - 1) * k
    for m, ink, t in ((SOLVENT * (1 - BACK), GREY, ""), (RINSE, WATER, "water 25")):
        c.polygon([(x1, yb), (x1 + m * k, yb), (x1 + m * k, yb + 0.6), (x1, yb + 0.6)], fill=tint(ink, 0.5), color=ink, width=0.7)
        if t:
            words(c, x1 + m * k / 2, yb + 0.3, t)
        x1 += m * k
    words(c, x1 + 0.2, yb + 0.3, f"E = {batch():.1f}", pos="right")
    words(c, x0, yb - 0.45, "from the left: reagents 1.2, solvent 1.4, water 25", pos="right", colour="mutedtext")
    words(c, 11.5, yb - 0.45, f"PMI = {batch() + 1:.1f}", colour="ink")
    says(c, 13.2, 0.4, "our round numbers, for 1 kg of product")
