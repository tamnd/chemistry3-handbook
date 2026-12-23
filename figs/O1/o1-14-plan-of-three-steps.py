"""O1, Chapter 14, fig:map-three-plan. From pentanenitrile back to but-1-ene, with the forward step under each open arrow."""

from _o1_14 import backward, mol, page, words

from chb.figlib import FULL, figure

H = 2.7
PLAN = [("pentanenitrile", "cyanide ion", "bromide leaves"), ("1-bromobutane", "proton, then bromide", "water leaves"),
        ("butan-1-ol", "borane, then peroxide", "H and OH come in"), ("but-1-ene", "", "")]


@figure("o1-14-plan-of-three-steps", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A plan in four stations, read from the target with open arrows: pentanenitrile, 1-bromobutane, butan-1-ol, "
            "but-1-ene. Under each open arrow stands the forward step: the cyanide ion comes in and bromide leaves; a proton and "
            "then bromide come in and water leaves; borane and then a peroxide bring in H and OH. The carbon atoms are counted: 5, 4, "
            "4, 4.")
def three_steps(c):
    page(c, FULL, H)
    spots = [(0.4, 5.2), (7.0, 5.2), (0.4, 2.0), (7.0, 2.0)]
    for k, ((name, step, leaves), (x, y)) in enumerate(zip(PLAN, spots, strict=True)):
        d = mol(c, name, x, y, 0.72)
        n = sum(a.symbol == "C" for a in d.mol.atoms)
        words(c, x, y - 1.05, f"{name}, {n} C", "mutedtext", "right")
        if not step:
            continue
        at = 4.4 if k % 2 == 0 else 10.9
        backward(c, (at, y), 1.4)
        words(c, at + 0.7, y + 0.95, step, "accent")
        words(c, at + 0.7, y + 0.5, leaves, "accent")
