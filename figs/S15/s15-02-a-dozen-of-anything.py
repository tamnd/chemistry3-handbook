"""S15, Chapter 2, fig:doz-a-dozen-of-anything. Twelve eggs, twelve pencils, twelve molecules."""

from _s15 import page
from _s15_02 import egg, pencil

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

W = 2.54 * FULL / 3


@figure("s15-02-a-dozen-of-anything", size=(FULL, 1.75), kind="drawing",
        alt="Three boxes with a dozen things each: twelve eggs in three rows of four, twelve pencils in a row, and twelve molecules of water, each with one red ball of oxygen "
            "and two white balls of hydrogen.")
def dozen(c):
    page(c, FULL, 1.75)
    for k, t in enumerate(("12 eggs", "12 pencils", "12 molecules of water")):
        c.rounded_rect(k * W + 0.1, 0.75, (k + 1) * W - 0.1, 4.3, 0.1, color="muted", width=0.8, fill=tint("ink", 0.97))
        c.text(((k + 0.5) * W, 0.36), t, pos="center")
    for i in range(12):
        egg(c, 0.95 + 0.85 * (i % 4), 1.35 + 1.05 * (i // 4), 0.33)
        pencil(c, W + 0.55 + 0.31 * i, 1.35, length=2.3, w=0.19)
        ch.molecule(c, (2 * W + 0.8 + 0.96 * (i % 4), 1.4 + 1.05 * (i // 4)), "H2O", r=0.26, turn=37 * i)
