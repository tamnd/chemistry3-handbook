"""Q2, Chapter 10, fig:irn-trust. What is left after the best repair, for waves and for shifts."""

from _q2_10 import CARBON, FACTOR, FORMALDEHYDE, FULL, HUE, MAIN, acetone_three, carbon, dots, lines, page, tms

from chb.figlib import figure


ACETONE = (("C=O", 1731, 1700, 1950), ("CH$_3$", 1363.5, 1370, 1450), ("C-C", 1215.5, 1220, 1300))


@figure("q2-10-how-far-to-trust", size=(FULL, 3.0), kind="graph",
        alt="Two graphs. Left the misfits of nine bands of formaldehyde and acetone after the factor, with three methods, in wavenumbers. Right the misfits of four "
            "carbon shifts of ethanol and acetone for Hartree-Fock and for B3LYP with three sets, in ppm.")
def fig(c):
    page(c, FULL, 3.0)
    ways = (("HF", "6-31g*"), ("PBE", "6-31g*"), MAIN)
    left = {}
    for w in ways:
        r = [f_ * FACTOR[w] - m for f_, m in zip([v for v, _ in lines("formaldehyde", w)], FORMALDEHYDE)]
        a = [v for v, _ in lines("acetone", w)]
        r += [FACTOR[w] * a[i] - m for (_, m, _, _), i in zip(ACETONE, acetone_three())]
        left[w[0]] = r
    dots(c, (1.6, 1.35, 6.6, 6.4), left, "computed minus band / cm$^{-1}$", {k: HUE[k] for k in left}, 20)
    right = {}
    for w, n in ((("HF", "6-31g*"), "HF"), (MAIN, "B3LYP")):
        right[n] = [tms(w) - carbon(m, w)[k] - CARBON[m.replace("-anti", "")][k] for m in ("ethanol-anti", "acetone") for k in CARBON[m.replace("-anti", "")]]
    dots(c, (8.6, 1.35, 12.6, 6.4), right, "computed minus measured / ppm", {k: HUE[k] for k in right}, 5)
