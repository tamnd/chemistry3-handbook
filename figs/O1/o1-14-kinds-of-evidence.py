"""O1, Chapter 14, fig:map-evidence. Five kinds of evidence, and what each one can say and cannot say."""

from _o1_14 import INKS, grid, page

from chb.figlib import FULL, figure

H = 2.5
ROWS = [["", "it can say", "it cannot say"],
        ["the rate", "which particles are needed\\nup to the highest pass", "what happens after this pass"],
        ["the hand", "from which side the partner came", "how long the step takes"],
        ["heavy hydrogen", "if a C-H bond opens\\nin the slowest step", "which base takes the proton"],
        ["the solvent", "if charges grow on the way up", "at which atom they sit"],
        ["the products", "which of two passes is lower", "how the molecules went there"]]


@figure("o1-14-kinds-of-evidence", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with five rows. The rate can say which particles are needed up to the highest pass, and cannot say "
            "what happens after it. The hand can say from which side the partner came, and not how long the step takes. Heavy hydrogen "
            "can say if a C-H bond opens in the slowest step, and not which base takes the proton. The solvent can say if charges "
            "grow on the way up, and not at which atom they sit. The products can say which of two passes is lower, and not how "
            "the molecules went there.")
def kinds_of_evidence(c):
    page(c, FULL, H)
    grid(c, 0.3, 6.15, (2.7, 5.4, 4.9), [[t.replace("\\n", "\n") for t in r] for r in ROWS], pad=0.42, first=INKS)
