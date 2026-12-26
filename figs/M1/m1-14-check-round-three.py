"""M1, Chapter 14: two samples of the same PET with two numbers each."""

from _m1_14 import ONE, page, panel, rounds, words

from chb.figlib import FULL, figure

H = 1.6


@figure("m1-14-check-round-three", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two cards. Sample A: number average 24,300 grams per mole, crystalline share 25.3 percent. Sample B: number average 18,700 "
             "grams per mole, crystalline share 26.1 percent.")
def which_round(c):
    page(c, FULL, H)
    data = rounds()
    for k, (name, r) in enumerate((("A", data[1]), ("B", data[3]))):
        x = 0.6 + 6.4 * k
        panel(c, x, 0.35, x + 5.9, 3.7, ONE, k=0.96)
        words(c, x + 0.45, 3.2, name)
        words(c, x + 2.95, 2.3, f"$M_\\mathrm{{n}}$ = {r[1]:,.0f} g/mol")
        words(c, x + 2.95, 1.3, f"crystalline share: {r[4]:.1f} \\%")
