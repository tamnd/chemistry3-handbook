"""B3, Chapter 5, fig:dmg-summary. Three causes, what each leaves, and the way back."""

from _b3 import EDGE, page
from _b3_01 import panel, words
from _b3_05 import HOT, comb, tie
from chb.figlib import FULL, figure

ROWS = (("water", "a letter is lost, or C becomes U", "cut out, fill, close", "#0284C7"), ("oxygen", "G becomes oG", "cut out, fill, close", "#C2410C"), ("light", "two T are joined", "cut a patch, or use light", "#6D28D9"))


@figure("b3-05-summary-damage", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three rows. Water leaves a strand with an empty sugar and a U, oxygen leaves a marked G, and light leaves two joined T. Beside each stands the way of repair. An arrow at the foot says that a copying before the repair makes a mutation.")
def summary_damage(c):
    page(c, FULL, 2.9)
    for x, t in ((0.4, "the cause"), (2.4, "what it leaves"), (9.3, "the way back")):
        words(c, x, 6.95, t, "right", "mutedtext")
    for j, (cause, left, back, ink) in enumerate(ROWS):
        y = 5.75 - 1.75 * j
        panel(c, 0.1, y - 0.8, 13.36, y + 0.8, ink, 0.95)
        words(c, 0.4, y, cause, "right", ink)
        words(c, 5.0, y, left, "right")
        words(c, 9.7, y, back, "right")
        xs = comb(c, 2.6, y - 0.4, ("A_UG", "ACGT", "GTTA")[j], ends=False, pitch=0.56, width=0.44, red=((2,), (2,), ())[j])
        if j == 1:
            c.circle((xs[2] + 0.24, y + 0.42), 0.13, fill="white", color=HOT, width=1.4)
            words(c, xs[2] + 0.24, y + 0.42, r"\footnotesize O", colour=HOT)
        if j == 2:
            tie(c, xs[1], xs[2], y - 0.4)
    c.arrow((0.4, 0.6), (1.7, 0.6), color=EDGE, width=1.8)
    words(c, 1.95, 0.6, "copied before the repair: a mutation, and no mark is left", "right")
