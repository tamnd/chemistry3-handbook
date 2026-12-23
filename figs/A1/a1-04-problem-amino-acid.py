"""A1, Chapter 4, the figure of the problem on glycine. Its three forms and the two constants between them."""

from _a1_04 import ANALYTE, GREY, STRUT, page, tint

from chb.figlib import FULL, figure

FORMS = (r"$\mathrm{H_3N^+{-}CH_2{-}COOH}$", r"$\mathrm{H_3N^+{-}CH_2{-}COO^-}$", r"$\mathrm{H_2N{-}CH_2{-}COO^-}$")
PK = (2.350, 9.778)


@figure("a1-04-problem-amino-acid", size=(FULL, 0.95), aspect="auto", kind="drawing",
        alt="Three boxes in a row with double arrows between them. First, glycine with a plus charge on nitrogen and a whole acid group. Then, with a plus charge on nitrogen and "
            "a minus charge on the acid group. Last, with a free amino group and a minus charge. Over the arrows stand 2.35 and 9.78.")
def forms(c):
    page(c, FULL, 0.95)
    for k, words in enumerate(FORMS):
        x = 1.95 + 4.78 * k
        c.rounded_rect(x - 1.85, 0.65, x + 1.85, 1.65, 0.1, fill=tint(ANALYTE, 0.9), color=GREY, width=0.9)
        c.text((x, 1.15), STRUT + words, size="small")
        if k < 2:
            c.arrow((x + 1.95, 1.15), (x + 2.83, 1.15), color=GREY, width=1.0, both=True)
            c.text((x + 2.39, 1.6), f"{PK[k]:.2f}", color="mutedtext", size="small")
    c.text((6.73, 0.25), STRUT + r"over each arrow: p$K_\mathrm{a}$", color="mutedtext", size="small")
