"""Q2, Chapter 2, fig:lev-other. Eight levels and two questions. Data: data/Q2/many-levels, errors.csv and butane.csv."""
from _q2_02 import COLOUR, FULL, KJ, STRUT, apart, by_others, figure, level, page, table
from _q2_02_shop import shop

GAP = 0.598 * 4.184          # kJ/mol, the set ACONF


@figure("q2-02-same-method-other-question", size=(FULL, 3.1), kind="drawing",
        alt="Two upright scales. The left one has the mean size of the error for fifteen reactions, the right one the size of the error for the gap between two shapes of butane. A line joins the two places of each of eight levels, and many of the lines cross.")
def other(c):
    page(c, FULL, 3.1)
    left = {k: b["size"] for k, b in shop().items() if k != ("HF", "STO-3G")}
    right = {(r["method"], r["set"]): abs((float(r["gauche_Eh"]) - float(r["anti_Eh"])) * KJ - GAP) for r in table("many-levels", "butane")}
    top, x0, x1, keys = (max(left.values()), 1.9), 4.4, 9.0, list(left)
    for x, words in ((x0, "fifteen reactions"), (x1, "one gap of butane")):
        c.arrow((x, 0.6), (x, 6.9), color="muted", width=1.0)
        c.text((x, 7.4), STRUT + words)
        c.text((x, 0.3), STRUT + "0", color="muted")
    a, b = ([0.6 + 5.8 * s[k] / t for k in keys] for s, t in ((left, top[0]), (right, top[1])))
    for k, ya, yb, wa, wb in zip(keys, a, b, apart(a, 0.42), apart(b, 0.42), strict=True):
        colour = COLOUR[k[0]]
        c.segment((x0, ya), (x1, yb), color=colour, width=1.2, dash="dashed" if k[1] in ("6-31G*", "cc-pVDZ") else "solid")
        by_others(c, (x0, ya), colour)
        by_others(c, (x1, yb), colour)
        c.text((x0 - 0.25, wa), STRUT + f"{level(*k)}  {left[k]:.1f}", pos="left", gap=0, color=colour, size="small")
        c.text((x1 + 0.25, wb), STRUT + f"{right[k]:.2f}  {level(*k)}", pos="right", gap=0, color=colour, size="small")
