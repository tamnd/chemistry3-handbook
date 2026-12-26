"""O2, Chapter 7, fig:ald-check-enone. Three aldols: which one can lose water?"""

from _o2_07 import FULL, chain, fields, figure, page, panel, say, tag

H = 1.65


@figure("o2-07-check-aldol-or-enone", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields. A: 3-hydroxy-2-methylpentanal, with one H atom at the alpha carbon. B: 4-hydroxy-4-methylpentan-2-one, with a CH2 beside the C=O. C: 3-hydroxy-2,2,4-trimethylpentanal, with two methyl groups at the alpha carbon.")
def draw(c):
    page(c, FULL, H)
    for b, letter, text, name in zip(fields(c, 2.54 * H, 1, 3), "ABC", ("C C C(O) | C(C) C(=O)", "C C(O)(C) | C C(=O) C", "C C(C) C(O) | C(C)(C) C(=O)"),
                                     (("3-hydroxy-", "2-methylpentanal"), ("4-hydroxy-", "4-methylpentan-2-one"), ("3-hydroxy-", "2,2,4-trimethylpentanal")), strict=True):
        panel(c, *b)
        tag(c, letter, b[0] + 0.35, b[3] - 0.38)
        chain(c, text, (b[0] + b[2]) / 2 + 0.05, 2.4, 0.68, shade=False, new=False)
        for j in (0, 1):
            say(c, (b[0] + b[2]) / 2, 0.8 - 0.42 * j, name[j])
