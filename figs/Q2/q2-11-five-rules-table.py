"""Q2, Chapter 11, fig:chg-rules. Five rules, their questions and their weak places."""

from _q2_11 import FULL, GREY, RULES, RULE_HUE, grid_table, page

from chb.figlib import figure


@figure("q2-11-five-rules-table", size=(FULL, 2.35), kind="drawing",
        alt="A table with three columns. Mulliken: how much of the functions of this atom is in use, no limit with wide functions. Löwdin: the same with functions made "
            "square, still moves with the set. Intrinsic: how full are the orbitals of the free atom, which free atom. Hirshfeld: which share would free atoms have here, "
            "small charges. Field: what does a neighbour feel, blind for buried atoms.")
def fig(c):
    page(c, FULL, 2.35)
    r = [["Mulliken", "How much of this atom's functions is used?", "wide functions: no limit"],
         ["Löwdin", "The same, after they were made square?", "moves with the set"],
         ["intrinsic", "How full are the free atom's orbitals now?", "which free atom?"],
         ["Hirshfeld", "What share would the free atoms have here?", "charges come out small"],
         ["field", "Which charges does a neighbour feel?", "blind for buried atoms"]]
    t = grid_table(c, r, ["rule", "the question that it answers", "weak place"], [2.1, 6.9, 4.35], (0.05, 5.8), height=0.92, color=GREY)
    for i, k in enumerate(RULES):
        t.tint(row=i, col=0, color=RULE_HUE[k], k=0.82)
