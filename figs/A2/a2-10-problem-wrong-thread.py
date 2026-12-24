"""A2, Chapter 10, fig:crs-break-it. A board with a verdict and six threads, one of them too much, for a problem."""

from _a2_10 import CARBON, COSY, FULL, HMBC, PROTON, STRUT, WIDE, bend, board, figure, page, pin, suspect

SEEN = {"a": (128.5, 7.88), "b": (128.0, 7.28), "c": (28.9, 2.71), "d": (26.5, 2.58), "e": (15.2, 1.26)}


@figure("a2-10-problem-wrong-thread", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A board. Left a card with the skeleton of 1-(4-methylphenyl)propan-1-one. Right the protons a to e in one column and the carbon lines 197.8, 150.0, "
            "134.9 and 28.9 in another. A blue thread joins c with e. Dashed threads join a with 197.8, c with 150.0, d with 134.9, d with 197.8 and e with 28.9.")
def wrong(c):
    page(c, FULL, 2.9)
    board(c, 0.05, 0.05, WIDE - 0.05, 7.3)
    suspect(c, "structures/1-4-methylphenyl-propan-1-one.yaml", 3.35, 3.7, 5.7, 5.0, "1-(4-methylphenyl)propan-1-one", bond=0.95)
    pin(c, 3.35, 6.0)
    y = {n: 5.95 - 1.15 * k for k, n in enumerate("abcde")}
    z = {v: 5.6 - 1.35 * k for k, v in enumerate((197.8, 150.0, 134.9, 28.9))}
    for n, (_, v) in SEEN.items():
        c.rounded_rect(7.35, y[n] - 0.36, 9.15, y[n] + 0.36, 0.08, color=PROTON, width=0.9, fill="white")
        c.text((8.25, y[n]), STRUT + f"{n}, {v:.2f}", color=PROTON)
    for v, h in z.items():
        c.rounded_rect(11.6, h - 0.36, 13.1, h + 0.36, 0.08, color=CARBON, width=0.9, fill="white")
        c.text((12.35, h), STRUT + f"{v:.1f}", color=CARBON)
    for n, v in (("a", 197.8), ("c", 150.0), ("d", 134.9), ("d", 197.8), ("e", 28.9)):
        c.path([(9.2, y[n]), (11.55, z[v])], color=HMBC, width=1.6, dash="dashed", arrow="->")
    c.path(bend((7.3, y["c"]), (7.3, y["e"]), -0.42), color=COSY, width=1.8)
    c.text((8.25, 6.75), STRUT + "protons", color="mutedtext")
    c.text((12.35, 6.75), STRUT + "carbon lines", color="mutedtext")
