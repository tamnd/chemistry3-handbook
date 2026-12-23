"""O1, Chapter 8, fig:sub-ladder. Ten partners in the order of their rates with bromomethane in methanol, from an open textbook."""

from _o1_08 import IN, page, tint, words

from chb.figlib import FULL, figure

ORDER = ((r"H_2O", "O"), (r"CH_3CO_2^-", "O"), (r"NH_3", "N"), (r"Cl^-", "Cl"), (r"Br^-", "Br"), (r"HO^-", "O"), (r"CH_3O^-", "O"), (r"I^-", "I"),
         (r"CN^-", "C"), (r"CH_3S^-", "S"))
assert len(ORDER) == 10


@figure("o1-08-ladder-of-nucleophiles", size=(FULL, 2.2), kind="drawing",
        alt="Ten steps that rise from left to right, from slow to fast with bromomethane: water, ethanoate, ammonia, chloride, bromide, hydroxide, methoxide, iodide, "
            "cyanide and methanethiolate. Below each one stands the atom that gives the pair: O, O, N, Cl, Br, O, O, I, C, S.")
def ladder(c):
    page(c, FULL, 2.2)
    w = 1.26
    for k, (formula, atom) in enumerate(ORDER):
        x, y = 0.45 + w * k, 1.25 + 0.31 * k
        heavy = atom in ("Cl", "Br", "I", "S")
        c.polygon([(x, 1.0), (x + w, 1.0), (x + w, y), (x, y)], fill=tint(IN, 0.55 if heavy else 0.85), color=None)
        c.segment((x, y), (x + w, y), color=IN, width=1.6)
        c.label((x + w / 2, y + 0.32), r"\mathrm{%s}" % formula, pos="center")
        c.label((x + w / 2, 0.62), r"\mathrm{%s}" % atom, pos="center", color="mutedtext")
    words(c, 0.45, 0.17, "the atom that gives the pair; dark steps are atoms of the third row and below", "mutedtext", "right")
    c.path([(1.2, 3.3), (5.4, 4.35)], color="ink", width=0.8, arrow="->")
    words(c, 1.2, 4.35, "faster", "ink", "right")
