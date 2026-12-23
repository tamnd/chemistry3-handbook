"""O1, Chapter 12, fig:rad-check-kind. A check question: six steps of bromine and ethane. Start, turn or end?"""

from _o1_12 import page, words

from chb.figlib import FULL, figure, particles

H = 1.75
DOT = r"\,{\bullet}"
STEPS6 = [("Br_2", "2" + r"\,Br" + DOT, {"Br2": 1}, {"Br": 2}),
          ("C_2H_5" + DOT + "+Br_2", "C_2H_5Br+Br" + DOT, {"C2H5": 1, "Br2": 1}, {"C2H5Br": 1, "Br": 1}),
          ("2" + r"\,C_2H_5" + DOT, "C_4H_{10}", {"C2H5": 2}, {"C4H10": 1}),
          ("Br" + DOT + "+C_2H_6", "HBr+C_2H_5" + DOT, {"Br": 1, "C2H6": 1}, {"HBr": 1, "C2H5": 1}),
          ("C_2H_5" + DOT + "+Br" + DOT, "C_2H_5Br", {"C2H5": 1, "Br": 1}, {"C2H5Br": 1}),
          ("C_2H_5" + DOT + "+HBr", "C_2H_6+Br" + DOT, {"C2H5": 1, "HBr": 1}, {"C2H6": 1, "Br": 1})]


@figure("o1-12-check-which-kind-of-step", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six steps with letters. A: Br2 gives two bromine atoms. B: an ethyl radical and Br2 give bromoethane and a bromine atom. C: two ethyl "
            "radicals give butane. D: a bromine atom and ethane give HBr and an ethyl radical. E: an ethyl radical and a bromine atom give "
            "bromoethane. F: an ethyl radical and HBr give ethane and a bromine atom.")
def check_which_kind(c):
    page(c, FULL, H)
    for i, (a, b, left, right) in enumerate(STEPS6):
        particles.conserved(left, right)
        x, y = 0.4 + 6.9 * (i % 2), 3.75 - 1.45 * (i // 2)
        words(c, x, y, "ABCDEF"[i], "accent", pos="right")
        c.label((x + 0.7, y), r"\mathrm{%s\;\longrightarrow\;%s}" % (a, b), pos="right")
