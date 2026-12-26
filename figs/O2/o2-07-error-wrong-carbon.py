"""O2, Chapter 7, fig:ald-wrong-carbon. The branch of propanal with itself: once on the wrong side and once right."""

from _o2_07 import FULL, chain, cross, fields, figure, hook, page, panel, say

H = 1.85


@figure("o2-07-error-wrong-carbon", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two fields, each with an aldol of six carbon atoms. Left, with a cross: 3-hydroxy-4-methylpentanal, whose methyl branch sits on the blue side of the taker. Right, with a hook: 3-hydroxy-2-methylpentanal, whose methyl branch sits on the orange alpha carbon atom.")
def draw(c):
    page(c, FULL, H)
    for k, (b, text, name, words) in enumerate(zip(fields(c, 2.54 * H, 1, 2), ("C C(C) C(O) | C C(=O)", "C C C(O) | C(C) C(=O)"),
                                                   ("3-hydroxy-4-methylpentanal", "3-hydroxy-2-methylpentanal"), ("the branch on the side of the taker", "the branch at the alpha carbon"), strict=True)):
        x = (b[0] + b[2]) / 2
        panel(c, *b)
        chain(c, text, x, 2.85, 0.84)
        (hook if k else cross)(c, b[0] + 0.45, b[3] - 0.45)
        say(c, x, 0.98, name)
        say(c, x, 0.42, words, "mutedtext")
