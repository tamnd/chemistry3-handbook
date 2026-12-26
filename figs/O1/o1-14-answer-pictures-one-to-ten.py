"""O1, Chapter 14, fig:map-answers-one. Key drawings of the answers 1 to 10."""

from _o1_14 import answers, page

from chb.figlib import FULL, figure

H = 3.55
ROWS = [
    (["2-bromo-3-methylbutane", "2-bromo-2-methylbutane"], ["mostly", "the second"]),
    (["2-ethylsulfanylbutane-s"], ["turned:", "R gives S"]),
    ([("2-methylpropan-2-ol", 0.55), ("2-methylpropene", 0.55)], ["much and", "a little"]),
    (["2-methylbut-2-ene", "2-methylbut-1-ene"], ["about", "70 : 30"]),
    (["1-bromo-2-2-dimethylpropane"], ["nearly all of it", "is still there"]),
    (["hex-3-yne"], ["two carbon", "atoms more"]),
    (["1-bromo-1-methylcyclohexane"], ["no hand"]),
    ([("1-2-dibromocyclohexane-1r2r", 0.52), ("1-2-dibromocyclohexane-1s2s", 0.52)], ["both hands"]),
    ([("2-3-dibromobutane-meso", 0.5), ("2-3-dibromobutane-2r3r", 0.5)], ["E: meso", "Z: the pair"]),
    (["2-methylcyclohexan-1-ol-1r2r"], ["and its", "mirror image"]),
]


@figure("o1-14-answer-pictures-one-to-ten", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Ten answers. 1: a little 2-bromo-3-methylbutane and mostly 2-bromo-2-methylbutane. 2: the (S) sulfide. 3: much "
            "2-methylpropan-2-ol and a little 2-methylpropene. 4: 2-methylbut-2-ene and 2-methylbut-1-ene, about 70 "
            "to 30. 5: the bromide is still there. 6: hex-3-yne. 7: 1-bromo-1-methylcyclohexane. 8: both hands of "
            "trans-1,2-dibromocyclohexane. 9: meso-2,3-dibromobutane from E, and the pair of two hands from Z. 10: "
            "trans-2-methylcyclohexan-1-ol and its mirror image.")
def answers_one_to_ten(c):
    page(c, FULL, H)
    answers(c, 1, ROWS)
