"""T4, Chapter 10, fig:ole-step-the-cycle. The ring of palladium as a row of stations, and who holds the two electrons."""

from _t4_10 import COPPER, FULL, GOOD, GREY, METAL, arrow, f, figure, page, tint, words

H = 2.7
CC = r"$\mathrm{H_2C{=}CH_2}$"
ROW = [([f("Pd^2+"), CC], "+2", ["still in", "the ethene"], GOOD), ([CC, "on", f("Pd^2+")], "+2", ["ethene, pulled", "to the metal"], GOOD),
       ([r"$\mathrm{CH_2{-}OH}$", r"$\mathrm{CH_2{-}Pd}$"], "+2", ["the bond of", "C and Pd"], METAL), ([f("CH3CHO"), "leaves", f("Pd^0")], "0", ["the", "palladium"], METAL),
       ([f("Pd^2+"), r"$2\,\mathrm{Cu^+}$"], "+2", ["the two", "coppers"], COPPER)]


@figure("t4-10-step-the-cycle", size=(FULL, H), kind="drawing",
        alt="Five boxes in a row, joined by four numbered arrows: palladium with charge 2 plus beside ethene, ethene on the metal, the chain with OH bound to the "
            "metal, palladium with charge 0 while ethanal leaves, and palladium with charge 2 plus again beside two copper ions. Below stand the holders of the "
            "two electrons: ethene, ethene, the bond, palladium, copper.")
def views(c):
    page(c, FULL, H)
    w, step = 2.05, 2.72
    for k, (what, charge, who, ink) in enumerate(ROW):
        x = 1.3 + step * k
        c.rounded_rect(x - w / 2, 3.35, x + w / 2, 5.45, 0.12, fill="#ffffff", color="ink", width=1.1)
        words(c, x, 4.4, what, line=0.55)
        c.rounded_rect(x - 0.35, 5.6, x + 0.35, 6.05, 0.1, fill=tint(METAL, 0.8), color=METAL, width=0.8)
        words(c, x, 5.82, charge, colour=METAL)
        for s in (-1, 1):
            c.point((x + 0.15 * s, 2.45), color=ink, r=2.8)
        words(c, x, 1.75, who, colour=ink)
        if k:
            arrow(c, [(x - step + w / 2 + 0.06, 4.4), (x - w / 2 - 0.06, 4.4)], colour=METAL, width=1.6)
            words(c, x - step / 2, 4.85, str(k), colour=METAL)
    c.segment((0.3, 2.9), (13.1, 2.9), color=GREY, width=0.7, dash="dashed")
    words(c, 0.3, 6.45, "charge counted for the palladium", pos="right", colour=METAL)
    words(c, 0.3, 0.8, "Below the line: who holds the two electrons.", pos="right", colour=GREY)
