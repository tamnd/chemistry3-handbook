"""O3, Chapter 7, fig:ham-rho-ladder. The slopes of ten reactions as bars."""

from _o3_07 import FULL, POOR, RHO, RICH, bar, figure, page, say

WORDS = {"anilinium ions": "anilinium ions give a proton", "phenols": "phenols give a proton", "benzoic acids in water": "benzoic acids give a proton",
         "phenylacetic acids": "phenylacetic acids give a proton", "ethyl benzoates with OH-": "ethyl benzoates with hydroxide",
         "benzhydryl chlorides with ethanol": "diphenylmethyl chlorides with ethanol"}


@figure("o3-07-rho-ladder", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Bars for the slopes of ten reactions. Anilinium ions give a proton 2.77, ethyl benzoates with hydroxide 2.43, phenols give a "
            "proton 2.11, benzoic acids give a proton 1.00, phenylacetic acids give a proton 0.49, benzoic acids with methanol and acid "
            "minus 0.23, phenoxides with iodoethane minus 0.99, benzyl chlorides with water minus 2.18, anilines with benzoyl chloride "
            "minus 2.78, diphenylmethyl chlorides with ethanol minus 5.09.")
def rho_ladder(c):
    page(c, FULL, 3.0)
    at = lambda v: 10.0 + 0.62 * v
    rows = sorted(RHO.items(), key=lambda r: -r[1])
    top = 6.75
    for k, (what, v) in enumerate(rows):
        y = top - 0.6 * k
        bar(c, at(0), y, 0.62 * v, 0.28, RICH if v > 0 else POOR, 0.45)
        say(c, 0.1, y, WORDS.get(what, what), pos="right")
        say(c, at(v) + (0.12 if v > 0 else -0.12), y, f"${v:.2f}$", pos="right" if v > 0 else "left")
    c.segment((at(0), top + 0.35), (at(0), top - 9 * 0.6 - 0.35), color="ink", width=1.0)
    say(c, at(0) + 0.15, 0.55, "richer", RICH, "right")
    say(c, at(0) - 0.15, 0.55, "poorer", POOR, "left")
    say(c, at(0), top + 0.62, r"$\rho$")
