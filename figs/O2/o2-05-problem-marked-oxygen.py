"""O2, Chapter 5, fig:acy-problem-mark. Methyl benzoate with heavy oxygen in the C=O, hydroxide, and two frames for the reader."""

from _o2_05 import IN, OUT, R3, general, heavy, page, panel, way, words

from chb.figlib import FULL, figure

H = 2.0
ESTER = "[C:1]1([C:2](=[O:3])[O:4][CH3:5])=[CH:11][CH:12]=[CH:13][CH:14]=[CH:15]1"
XY = {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5), 5: (2 * R3, 0), 11: (-R3, -1.5), 12: (-2 * R3, -2), 13: (-3 * R3, -1.5), 14: (-3 * R3, -0.5), 15: (-2 * R3, 0)}


@figure("o2-05-problem-marked-oxygen", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: methyl benzoate with a filled dot at the oxygen atom of its C=O, and a hydroxide ion without a dot. An arrow leads to two empty frames. The first has the "
            "words ester that is left over, the second the words what has formed.")
def marked(c):
    page(c, FULL, H)
    _, at = general(c, ESTER, XY, 0.3, 2.6, {}, {4: OUT}, bond=0.78)
    heavy(c, at(3))
    words(c, 4.05, 2.7, "+")
    words(c, 4.85, 2.7, r"$\mathrm{HO^{-}}$", IN)
    way(c, 5.5, 2.7, 0.95)
    words(c, 5.97, 2.25, "then stop", "muted")
    for x0, x1, t in ((6.85, 9.95, "ester that is left over"), (10.15, 13.36, "what has formed")):
        panel(c, x0, 0.55, x1, 4.8, "accent", 0.97, dash="dashed")
        words(c, (x0 + x1) / 2, 4.4, t)
        words(c, (x0 + x1) / 2, 2.6, "?", "accent")
