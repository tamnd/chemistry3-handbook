"""S14, Chapter 1, fig:tie-where-the-ways-live. The first guess from the two places on the table."""

from _s14_01 import tint

from chb.figlib import FULL, elements, figure, ptable, style

METAL, NONMETAL, BETWEEN = "#0D9488", "#B45309", "#86198F"       # the colours of S13
NON = "H He C N O F Ne P S Cl Ar Se Br Kr I Xe".split()
MID = "B Si Ge As Sb Te".split()
OPEN = ["At", "Rn", "Ts", "Og", "Nh", "Fl", "Mc", "Lv", "Cn", "Mt", "Ds", "Rg"]
SHOWN = {s for s in elements.SYMBOLS if elements.element(s).number <= 88 and not 56 < elements.element(s).number < 72 and s not in OPEN}
COLOURS = {s: "#" + style.tint((NONMETAL if s in NON else BETWEEN if s in MID else METAL).lstrip("#"), 0.78) for s in SHOWN}


@figure("s14-01-where-the-ways-live", size=(FULL, 2.95), kind="periodic-table",
        alt="The periodic table without its two lowest rows, in three tints. Metals fill the left and the middle, non-metals the upper right with hydrogen at "
            "the upper left, and six elements stand between. The key says: metal with non-metal, give; non-metal with non-metal, share; metal alone, pool.")
def where(c):
    ptable.ptable(c, colours=COLOURS, only=SHOWN)
    for k, (a, b, word) in enumerate(((METAL, NONMETAL, "give"), (NONMETAL, NONMETAL, "share"), (METAL, METAL, "pool"))):
        y = -0.65 - 0.95 * k
        for x, colour, name in ((2.75, a, "metal"), (6.15, b, "metal")):
            text = "non-metal" if colour == NONMETAL else name
            c.path([(x, y - 0.36), (x + 2.75, y - 0.36), (x + 2.75, y + 0.36), (x, y + 0.36)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.78))
            c.text((x + 1.375, y), text, pos="center", size="footnotesize")
        c.text((5.83, y), "+", pos="center")
        c.text((9.1, y), rf"\textbf{{{word}}}", pos="right")
