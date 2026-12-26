"""O3, Chapter 4, fig:sup-check-h0. Four labels of four liquids."""

from _o3_04 import GREY, page, tint, words

from chb.figlib import FULL, figure

H = 1.5
LIQUIDS = (("A", "thin hydrochloric", "acid, 0.01 mol/L"), ("B", "vinegar,", "5 percent acid"), ("C", "trifluoroacetic", "acid, pure"), ("D", "sulfuric acid,", "pure"))


@figure("o3-04-check-ph-or-h-zero", size=(FULL, H), kind="graph",
        alt="Four labels. A: thin hydrochloric acid, 0.01 mol/L. B: vinegar, 5 percent acid. C: trifluoroacetic acid, pure. D: sulfuric acid, pure.")
def labels(c):
    page(c, FULL, H)
    for k, (letter, one, two) in enumerate(LIQUIDS):
        x = 0.1 + 3.35 * k
        c.rounded_rect(x, 0.3, x + 3.2, 3.5, 0.15, color=GREY, width=0.9, fill=tint(GREY, 0.94))
        c.circle((x + 1.6, 2.75), 0.3, fill="white", color="ink", width=1.0)
        words(c, x + 1.6, 2.75, letter)
        words(c, x + 1.6, 1.75, one)
        words(c, x + 1.6, 1.2, two)
