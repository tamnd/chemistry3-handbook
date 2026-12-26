"""O2, Chapter 12, fig:amn-amide. The two drawings of ethanamide that count most, and the ion with the proton at oxygen."""

from _o2_12 import PAIR, PROTON, mark, mole, page, panel, resonance, way, words

from chb.figlib import FULL, figure

H = 1.9


@figure("o2-12-amide-is-no-base", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, a box with two drawings of ethanamide and a double-headed arrow between them: one with a pair at nitrogen and a C=O double bond, one with a double bond to a nitrogen atom with plus and a "
            "minus at oxygen. Right, after an arrow with a proton, the ion with OH and a plus charge.")
def amide(c):
    page(c, FULL, H)
    y = 2.75
    panel(c, 0.1, 0.8, 7.7, 4.7, "muted", 0.95)
    d = mole(c, "acetamide", 1.75, y, 0.8, pairs=(3,), color="ink")
    mark(c, d, 3, PAIR, 0.3)
    resonance(c, 3.45, y, 0.9)
    mole(c, "ethanamide-charges-apart", 6.05, y, 0.8, color="ink")
    words(c, 3.9, 0.38, "one molecule")
    way(c, 8.1, y, 1.2, above=r"$+\ \mathrm{H^+}$")
    d = mole(c, "ethanamide-o-protonated", 11.4, y, 0.8, color="ink")
    mark(c, d, 4, PROTON, 0.3)
    words(c, 11.4, 0.38, "the proton is at oxygen", PROTON)
