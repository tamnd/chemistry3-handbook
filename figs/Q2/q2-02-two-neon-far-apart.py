"""Q2, Chapter 2, fig:lev-neon. How deep two neon atoms sit at each other by seven methods. Data: data/Q2/many-levels, neon.csv."""
from _q2_02 import COLOUR, FULL, INK, KJ, STRUT, bar, figure, lines, method, num, page, table

MOST = 600


@figure("q2-02-two-neon-far-apart", size=(FULL, 2.6), kind="drawing",
        alt="Seven bars for the energy that is needed to part two neon atoms, in joules per mole. The bar of HF is almost nothing. LDA has a bar that leaves the picture, with the number 2570. PBE has a long bar. "
            "The bar of B3LYP goes to the other side of zero. wB97X-D, MP2 and CCSD(T) have bars from 260 to 450.")
def neon(c):
    page(c, FULL, 2.6)
    zero, unit = 4.4, 6.6 / MOST
    for i, r in enumerate([r for r in table("many-levels", "neon") if r["method"] != "B97-D3"]):
        m, y = r["method"], 5.75 - 0.72 * i
        deep = (2 * float(r["ne_Eh"]) - float(r["ne2_Eh"])) * KJ * 1000
        end = zero + unit * min(deep, MOST)
        c.text((0.05, y), STRUT + method(m), pos="right", gap=0, color=COLOUR[m])
        bar(c, min(zero, end), y - 0.22, max(zero, end), y + 0.22, COLOUR[m])
        if deep > MOST:
            c.arrow((end, y), (end + 0.5, y), color=COLOUR[m], width=1.4)
        word = num(10 * round(deep / 10), 0)
        c.text((end + (0.6 if deep > MOST else 0), y) if deep > 0 else (end, y), STRUT + word, pos="right" if deep > 0 else "left", gap=5)
    c.segment((zero, 0.95), (zero, 6.15), color=INK, width=1.1)
    lines(c, zero, 0.55, "0")
    c.text((zero + 0.4, 0.55), STRUT + "energy to part the two atoms, J/mol", pos="right", gap=0, color="muted")
    c.text((zero - 0.4, 0.55), STRUT + "they do not hold", pos="left", gap=0, color="muted")
