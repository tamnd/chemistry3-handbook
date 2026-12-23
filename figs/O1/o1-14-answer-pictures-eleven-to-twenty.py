"""O1, Chapter 14, fig:map-answers-two. Key drawings of the answers 11 to 20."""

from _o1_14 import answers, page

from chb.figlib import FULL, figure

H = 3.55
ROWS = [
    ([("3-bromobut-1-ene", 0.5), ("1-bromobut-2-ene", 0.5)], ["cold 71 : 29", "warm 15 : 85"]),
    (["2-bromo-2-methylpropane"], ["the weakest", "C-H bond goes"]),
    ([("1-bromopropane", 0.55), ("2-bromopropane", 0.55)], ["with a radical,", "without one"]),
    (["2-chloro-2-methylpropane"], ["by a cation"]),
    ([], ["phenol: nearly all an ion", "ethanol: about 1 in 80", "(1 mol/L of hydroxide)"]),
    ([("2-methoxy-2-methylpropan-1-ol", 0.47), ("1-methoxy-2-methylpropan-2-ol", 0.47)], ["acid,", "base"]),
    ([("4-tert-butylcyclohexene", 0.55)], ["the cis bromide", "is faster"]),
    ([("butanoic-acid", 0.5), ("butan-2-one", 0.5)], ["and no", "reaction"]),
    ([], ["the hydrogen atom of the", "O-H group moves"]),
    (["oxolane"], ["a ring from", "one molecule"]),
]


@figure("o1-14-answer-pictures-eleven-to-twenty", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Ten answers. 11: 3-bromobut-1-ene and 1-bromobut-2-ene, 71 to 29 when cold and 15 to 85 when warm. 12: "
            "2-bromo-2-methylpropane. 13: 1-bromopropane with a radical and 2-bromopropane without one. 14: "
            "2-chloro-2-methylpropane. 15: phenol is nearly all an ion, and of ethanol about 1 in 80, "
            "with 1 mol/L of hydroxide. 16: 2-methoxy-2-methylpropan-1-ol with acid and 1-methoxy-2-methylpropan-2-ol with base. 17: 4-tert-"
            "butylcyclohexene; the cis bromide is faster. 18: butanoic acid, butan-2-one, and no reaction. 19: the "
            "hydrogen atom of the O-H group moves. 20: oxolane.")
def answers_eleven_to_twenty(c):
    page(c, FULL, H)
    answers(c, 11, ROWS)
