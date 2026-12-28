"""T4, Chapter 9, fig:crk-check-which-bond. A check question: butane and its three bonds between carbon atoms."""

from _t4_09 import figure, molecules, words

W, H = 4.77, 1.3


@figure("t4-09-check-which-bond", size=(W, H), aspect="auto", kind="drawing",
        alt="Butane with its four carbon atoms in a row and all hydrogens in the letters. The three bonds have the letters a, b and c.")
def views(c):
    c.view(0, 2.54 * W, 0, 2.54 * H)
    d = molecules.state(c, molecules.mechanism("mechanisms/two-ethyl-radicals-meet.yaml"), 2, (2.4, 1.5), bond=1.9, letters="all")
    for k, letter in enumerate("abc"):
        words(c, (d.at[k][0] + d.at[k + 1][0]) / 2 + (0.15 if k == 0 else 0), 2.1, letter, colour="accent")
    words(c, 6.0, 0.6, "butane")
