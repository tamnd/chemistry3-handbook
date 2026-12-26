"""M1, Chapter 7: summary one life."""

from _m1_07 import ONE, RADICAL, TWO, box, page, sheet, words

from chb.figlib import FULL, figure


H = 2.55


@figure("m1-07-summary-one-life", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table of the four steps with what happens and the constant, and three boxes under it for one life of styrene: life 0.042 seconds, 228 units in each second, 9.7 units for each start.")
def summary(c):
    page(c, FULL, H)
    rows = (("step", "what happens", "rate"), ("birth", "the initiator breaks into two radicals", r"$2ek_\mathrm{d}[\mathrm{I}]$"), ("start", "a radical adds to the first monomer", "as fast as the birth"),
            ("growth", "one more unit, again and again", r"$k_\mathrm{p}[\mathrm{M}][\mathrm{M}\bullet]$"), ("end", "two living chains meet", r"$2k_\mathrm{t}[\mathrm{M}\bullet]^2$"))
    sheet(c, 0.4, 6.3, (2.2, 6.6, 4.0), rows, high=0.76, left=2)
    for x, a, b, ink in ((2.4, "life", "0.042 s", RADICAL), (6.8, "units in each second", "228", ONE), (11.2, "units for each start", "9.7", TWO)):
        box(c, x, 1.1, 3.7, 1.3, (a, b), ink)
    words(c, 4.6, 1.1, r"$\times$")
    words(c, 9.0, 1.1, "$=$")
