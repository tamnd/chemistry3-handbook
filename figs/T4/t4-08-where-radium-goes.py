"""T4, Chapter 8: uranium goes with the acid, radium with the gypsum"""

from _t4_08 import band, GYPSUM_INK, IRON_INK, page, panel, PHOSPHATE_INK, ROCK_INK, says, words, WRONG

from chb.figlib import FULL, figure

H = 2.4


@figure("t4-08-where-radium-goes", size=(FULL, H), aspect="auto", kind="drawing",
        alt="From the rock on the left two bands leave: uranium in green and radium in red. Most of the uranium goes up to the phosphoric acid. 80 percent of the radium goes down into the gypsum, and 20 percent up into the acid.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.3, 1.6, 2.7, 5.0, ROCK_INK, k=0.85)
    words(c, 1.5, 3.3, ["one gram", "of rock"])
    panel(c, 9.6, 3.75, 13.1, 5.5, PHOSPHATE_INK, k=0.9)
    words(c, 11.35, 4.62, ["phosphoric acid", "and fertilizer"], colour=PHOSPHATE_INK)
    panel(c, 9.6, 1.0, 13.1, 2.75, GYPSUM_INK, k=0.88)
    words(c, 11.35, 1.87, ["gypsum", "on the heap"], colour=GYPSUM_INK)
    band(c, (2.7, 4.2), (9.6, 5.0), 0.85, IRON_INK)
    band(c, (2.7, 3.7), (9.6, 2.45), 0.15, IRON_INK)
    band(c, (2.7, 2.95), (9.6, 4.2), 0.2, WRONG)
    band(c, (2.7, 2.45), (9.6, 1.7), 0.8, WRONG)
    words(c, 4.3, 5.1, "uranium", colour=IRON_INK)
    words(c, 4.3, 1.65, "radium", colour=WRONG)
    words(c, 8.4, 5.7, "most of it", colour=IRON_INK)
    words(c, 8.4, 1.0, r"80 \%", colour=WRONG)
    says(c, 13.3, 0.35, "drawn, only the 80 percent have a source")
