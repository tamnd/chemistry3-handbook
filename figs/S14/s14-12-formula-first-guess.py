"""S14, Chapter 12, fig:des-formula-first-guess. The first guess from two places on the table, and the elements to look out for."""

from _s14_12 import tint

from chb.figlib import FULL, elements, figure, ptable, style

METAL, NONMETAL, BETWEEN = "#0D9488", "#B45309", "#86198F"       # the colours of Chapter 1
NON = "H He C N O F Ne P S Cl Ar Se Br Kr I Xe".split()
MID = "B Si Ge As Sb Te".split()
OPEN = "At Rn Ts Og Nh Fl Mc Lv Cn Mt Ds Rg".split()
SHOWN = {s for s in elements.SYMBOLS if elements.element(s).number <= 88 and not 56 < elements.element(s).number < 72 and s not in OPEN}
COLOURS = {s: "#" + style.tint((NONMETAL if s in NON else BETWEEN if s in MID else METAL).lstrip("#"), 0.78) for s in SHOWN}
RULES = ((METAL, NONMETAL, "ions"), (NONMETAL, NONMETAL, "molecules"), (METAL, METAL, "a metal"))


@figure("s14-12-formula-first-guess", size=(FULL, 2.95), kind="periodic-table",
        alt="The periodic table without its two lowest rows, in three tints: metals, non-metals and six elements between. Thick frames stand around boron, carbon, silicon and "
            "germanium, which can build giant nets, and dashed ones around aluminium, tin and mercury, whose chlorides may share. The key gives the three first guesses.")
def guess(c):
    at = ptable.ptable(c, colours=COLOURS, only=SHOWN)
    for names, dash in (("B C Si Ge", "solid"), ("Al Sn Hg", "dashed")):
        for s in names.split():
            x, y = at[s]
            c.path([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], closed=True, color="ink", width=2.0, dash=dash)
    for k, (a, b, word) in enumerate(RULES):
        y = -0.65 - 0.95 * k
        for x, colour in ((2.75, a), (6.15, b)):
            c.path([(x, y - 0.36), (x + 2.75, y - 0.36), (x + 2.75, y + 0.36), (x, y + 0.36)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.78))
            c.text((x + 1.375, y), "non-metal" if colour == NONMETAL else "metal", pos="center", size="footnotesize")
        c.text((5.83, y), "+", pos="center")
        c.text((9.1, y), word, pos="right")
