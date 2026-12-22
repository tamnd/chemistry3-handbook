"""F4, Chapter 5, fig:ske-relay-cards. Ten cards with the skeletons of everyday substances, for the relay of formulas."""

from _f4_skel import MARK, page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
S = molecules.structure
TEN = (S("structures/ethanol.yaml"), S("structures/2-methylpropane.yaml"), S("structures/acetic-acid.yaml"), S("structures/acetone.yaml"),
       S("structures/glycerol.yaml"), S("structures/ethyl-acetate.yaml"), S("structures/2-2-4-trimethylpentane.yaml"),
       S("structures/paracetamol.yaml"), S("structures/menthol.yaml"), S("structures/limonene.yaml"))
assert [m.formula for m in TEN] == ["C2H6O", "C4H10", "C2H4O2", "C3H6O", "C3H8O3", "C4H8O2", "C8H18", "C8H9NO2", "C10H20O", "C10H16"]


@figure("f4-05-relay-cards", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="Ten cards in three rows, each with a number and one skeleton. 1: a chain of two carbons with OH. 2: a corner with three "
            "ends. 3: an end, a corner with a double line to O, and OH. 4: a corner with two ends and a double line to O. 5: three "
            "carbons with three OH. 6: a chain with an O in it and a double line to a second O. 7: a chain of five carbons with three "
            "branches. 8: a benzene ring with OH at one corner and, at the opposite one, a chain with NH and C=O. 9: a ring of six "
            "with OH and two branches. 10: a ring of six with a double line and two branches, one with a double line.")
def relay_cards(c):
    page(c, FULL, 3.55)
    k = 0
    for row, n in enumerate((4, 3, 3)):
        w, h = (13.36 - 0.25 * (n - 1)) / n, 2.82
        y = 6.12 - 3.02 * row
        for i in range(n):
            x = 0.05 + i * (w + 0.25)
            c.rounded_rect(x, y, x + w, y + h, 0.14, color="muted", width=0.8)
            c.text((x + 0.32, y + h - 0.34), rf"\strut \textbf{{{k + 1}}}", color=MARK)
            skeleton(c, TEN[k], (x + w / 2, y + h / 2), bond=0.62 if k == 7 else 0.7)
            k += 1
