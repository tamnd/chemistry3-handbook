"""S15, Chapter 12, fig:sig-problem-display. Four displays with different last places."""

from _s15 import STRUT, page, pocket_scale

from chb.figlib import FULL, figure


@figure("s15-12-problem-display", size=(FULL, 0.8), kind="drawing",
        alt="Four pocket scales. They show 5 g, 5.0 g, 4.97 g and 0.250 kg.")
def draw(c):
    page(c, FULL, 0.8)
    for k, words in enumerate(("5 g", "5.0 g", "4.97 g", "0.250 kg")):
        pocket_scale(c, 1.75 + 3.32 * k, 0.75, words, w=2.8)
        c.text((1.75 + 3.32 * k, 0.35), STRUT + "ABCD"[k])
