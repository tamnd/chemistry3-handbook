"""O2, Chapter 7, fig:ald-problem-esters. Four esters with their alpha carbon marked."""

from _o2_07 import FULL, alpha, chain, fields, figure, page, panel, say

H = 1.5


@figure("o2-07-problem-crossed-claisen", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four fields with one ethyl ester each. Ethyl acetate, ethyl propanoate and ethyl 2,2-dimethylpropanoate have a ring round the carbon atom beside C=O; this carbon atom carries three methyl groups in the last one. Ethyl formate has only H beside its C=O and no ring.")
def draw(c):
    page(c, FULL, H)
    for k, (b, text, name) in enumerate(zip(fields(c, 2.54 * H, 1, 4), ("C C(=O) O Et", "C C C(=O) O Et", "C(=O) O Et", "C C(C)(C) C(=O) O Et"),
                                            (("ethyl acetate",), ("ethyl propanoate",), ("ethyl formate",), ("ethyl 2,2-", "dimethylpropanoate")), strict=True)):
        x = (b[0] + b[2]) / 2
        panel(c, *b)
        _, at = chain(c, text, x, 2.35, 0.64)
        if k != 2:
            alpha(c, at(1 if k == 0 else 2), r=0.19)
        for j, words in enumerate(name):
            say(c, x, 0.8 - 0.42 * j, words)
