"""Q2, Chapter 10, fig:irn-trust. What is left after the best repair, for waves and for shifts."""

from _q2_10 import FACTOR, FORMALDEHYDE, FULL, HUE, HYBRID, MAIN, dots, lines, page, rests, thirteen, tms

from chb.figlib import figure


@figure("q2-10-how-far-to-trust", size=(FULL, 3.0), kind="graph",
        alt="Two graphs. Left the misfits of six bands of formaldehyde after the factor, with three methods, in wavenumbers. Right the misfits of the "
            "thirteen carbon shifts in ppm, with tetramethylsilane as the reference and with the line through the other molecules.")
def fig(c):
    page(c, FULL, 3.0)
    ways = (("HF", "6-31g*"), ("PBE", "6-31g*"), MAIN)
    left = {}
    for w in ways:
        left[w[0]] = [f_ * FACTOR[w] - m for f_, m in zip([v for v, _ in lines("formaldehyde", w)], FORMALDEHYDE)]
    dots(c, (1.6, 1.35, 6.6, 6.4), left, "computed minus band / cm$^{-1}$", {k: HUE[k] for k in left}, 20)
    right = {"reference": [tms() - s - d for _, _, d, s in thirteen()], "line": [-v for _, _, v in rests(honest=True)]}
    dots(c, (8.6, 1.35, 12.6, 6.4), right, "computed minus measured / ppm", {k: HYBRID for k in right}, 5)
