"""O2, Chapter 3, fig:imi-glutamate. 2-Oxoglutarate, an imine from ammonia, and the hydride of NADPH, in the pocket of an enzyme."""
# above the record 2-oxoglutarate, below the states of hydride-and-the-iminium-of-2-oxoglutarate. R is the chain with the second acid group,
# and the wavy line is the long rest of the coenzyme

from _o2_03 import CENTRE, FULL, IN, OUT, ce, figure, general, mark, move, page, sign, step, wavy, words

H = 3.5
way = step("hydride-and-the-iminium-of-2-oxoglutarate")
CHAIN = "[CH2:8][CH2:9][C:10](=[O:11])[O-:12]"
XY = {4: (0, 0), 5: (0, 1), 1: (-0.866, -0.5), 2: (-1.732, 0), 3: (-0.866, -1.5), 8: (0.866, -0.5)}


def state(c, k, x, y, **kw):
    s = way.states[k]
    xy = {a.map: p for a, p in zip(s.mol.atoms, s.mol.xy, strict=True)}
    return general(c, s.mol.smiles.replace(CHAIN, "[CH3:8]"), x, y, xy=xy, names={8: "R", 31: ""}, bond=0.68, **kw)


@figure("o2-03-cell-makes-glutamate", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above, 2-oxoglutarate with its ketone group and ammonia with a proton become an ion with C=N plus, and water leaves: the letters A and L. "
            "Below, the ring of NADPH hands a hydrogen atom with its two electrons to the carbon atom of C=N plus: the letter A. The product is "
            "glutamate, with an NH2 group, and NADP plus.")
def glutamate(c):
    page(c, FULL, H)
    y = 7.55
    d, at = general(c, "[O:2]=[C:1]([O-:3])[C:4](=[O:5])[CH3:8]", 1.0, y, xy=XY, names={8: "R"}, bond=0.68)
    mark(c, at(5), OUT)
    words(c, 1.95, 6.25, "2-oxoglutarate")
    words(c, 3.35, y, "$+$")
    words(c, 4.1, y, ce("NH4+"), IN)
    sign(c, 5.6, y, "->", 1.1)
    move(c, "A", 5.3, y + 0.42)
    move(c, "L", 5.9, y + 0.42)
    s = way.states[0]
    xy = {a.map: p for a, p in zip(s.mol.atoms, s.mol.xy, strict=True)}
    text = s.mol.smiles.replace(CHAIN, "[CH3:8]").split(".")[0]
    d, at = general(c, text, 6.75, y, xy=xy, names={8: "R"}, bond=0.68)
    mark(c, at(4), CENTRE)
    words(c, 9.05, y, "$+$")
    words(c, 9.8, y, ce("H2O"), OUT)
    words(c, 7.75, 6.25, "an imine with its proton")
    c.segment((0.2, 5.85), (13.26, 5.85), color="light", width=0.8)
    y = 3.05
    d, at = state(c, 0, 1.6, y, arrows=[(a.start, a.end) for a in s.arrows], pairs=(21,))
    mark(c, at(4), CENTRE)
    wavy(c, at(31), 270, 0.42, waves=2)
    words(c, at(24)[0] - 1.0, at(24)[1] - 0.9, "NADPH", pos="left")
    sign(c, 6.4, y + 0.6, "->", 1.1)
    move(c, "A", 6.4, y + 1.02)
    d, at = state(c, 1, 8.0, y)
    mark(c, at(5), IN)
    wavy(c, at(31), 270, 0.35, waves=2)
    words(c, at(8)[0] + 0.5, at(4)[1] + 0.35, "glutamate", pos="right")
    words(c, at(24)[0] - 1.0, at(24)[1] - 0.9, ce("NADP+"), pos="left")
