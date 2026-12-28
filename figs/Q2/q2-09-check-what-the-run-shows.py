"""Q2, Chapter 9, fig:spr-check-run. Check question: four sentences about the run."""

from _q2_09 import FIELD, FULL, card, page

from chb.figlib import figure


@figure("q2-09-check-what-the-run-shows", size=(FULL, 2.2), kind="drawing",
        alt="Four cards. A: argon at 85 kelvin has a first peak at 0.375 nanometre. B: these 108 balls have a first peak at 0.375 nanometre. C: the run proves "
            "that argon atoms are balls. D: a second seed moves the mean temperature by about one kelvin.")
def fig(c):
    page(c, FULL, 2.2)
    for i, (k, lines) in enumerate((("A", ["liquid argon at 85 K has", "its first peak at 0.375 nm"]), ("B", ["these 108 balls have", "their first peak at 0.375 nm"]),
                                    ("C", ["the run shows that", "argon atoms are balls"]), ("D", ["with another seed the mean", "temperature is 1.4 K higher"]))):
        x, y = 0.4 + 6.6 * (i % 2), 3.0 - 2.6 * (i // 2)
        card(c, x, y, x + 6.2, y + 2.2, [k] + lines, color=FIELD, k=0.94)
