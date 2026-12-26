"""M1, Chapter 2, fig:gnt-one-man. What Staudinger said and what he heard, in our words."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, bold, figure, frame, page, say, tint

SAID = [["It is one long molecule,", "tied by ordinary bonds."], ["I took the double bonds away,", "and it is still large."], ["The particles are large", "in every solvent."]]
HEARD = [["Clean your rubber,", "and it will crystallise."], ["Then some other weak", "force holds the crowd."], ["No molecule is larger", "than its box."]]


@figure("m1-02-a-word-with-one-man", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Six speech bubbles in three rows. Left, in blue, what Staudinger says: it is one long molecule; the double bonds are gone and it is still large; the particles are large in every solvent. Right, in orange, "
            "the answers: clean your rubber; some other weak force; no molecule is larger than its box.")
def man(c):
    page(c, FULL, 2.6)
    say(c, 3.05, 6.3, bold("he said"), color=CHAIN)
    say(c, 10.15, 6.3, bold("he heard"), color=SMALL)
    for k, (words, back) in enumerate(zip(SAID, HEARD, strict=True)):
        y = 5.15 - 1.95 * k
        frame(c, 0.1, y - 0.65, 6.0, y + 0.65, CHAIN, tint(CHAIN, 0.92), 1.0, r=0.2)
        say(c, 3.05, y + 0.21, words)
        frame(c, 7.2, y - 0.95, 13.1, y + 0.35, SMALL, tint(SMALL, 0.92), 1.0, r=0.2)
        say(c, 10.15, y - 0.09, back)
        c.arrow((6.1, y - 0.05), (7.1, y - 0.25), color=GREY, width=1.0)
