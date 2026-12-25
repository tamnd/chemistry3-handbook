"""O2, Chapter 8, fig:mic-check-near-far. Five partners and their enones, A to E, for the check."""

from _o2_08 import FULL, chain, fields, figure, page, ringenone, say, scene

H = 1.75
PARTNER = [r"$\mathrm{R{-}Li}$", r"$\mathrm{R{-}SH}$", r"$\mathrm{R_2Cu^{-}}$", r"$\mathrm{R{-}NH_2}$", r"$\mathrm{R{-}Mg{-}X}$"]


@figure("o2-08-check-near-or-far", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five fields, each with a partner above and an enone below. A: R-Li and CH2=CH-CO-CH3. B: R-SH and cyclohex-2-en-1-one. C: R2Cu minus and cyclohex-2-en-1-one. D: R-NH2 and CH2=CH-CO-CH3. E: R-Mg-X and CH3-CH=CH-CHO.")
def pairs(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 1, 5)):
        scene(c, b, "ABCDE"[k], "")
        x = (b[0] + b[2]) / 2
        say(c, x + 0.2, b[3] - 0.75, PARTNER[k])
        say(c, x, b[3] - 1.3, "+", "mutedtext")
        if k in (1, 2):
            ringenone(c, x, 1.4, 0.64)
        else:
            chain(c, "C C = C C(=O)" if k == 4 else "C = C C(=O) C", x, 1.4, 0.68, shade=False)
