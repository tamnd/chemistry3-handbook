"""M1, Chapter 7: electron moves on."""

from _m1_07 import lines, page, scheme, way, words

from chb.figlib import FULL, figure


H = 3.0


@figure("m1-07-electron-moves-on", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Upper row: a living chain end and a thiol, R, S and H. Three half arrows move the hydrogen atom to the chain and leave one electron on the "
            "sulfur atom. The chain has no dot now, and the sulfur atom has one. Lower row: the sulfur radical adds to styrene, and a new chain with one "
            "unit and one dot is there.")
def moves_on(c):
    page(c, FULL, H)
    name = "polystyrene-end-and-thiol"
    d, at = scheme(c, name, 1, 0.45, 5.65, bond=0.8, rest=(1,), group=(42,), glow=(3,))
    x = way(c, d.box[2] + 0.45, 6.0, 0.9)
    e, to = scheme(c, name, 2, x + 0.45, 5.65, bond=0.8, rest=(1,), group=(42,), glow=(41,))
    words(c, to(4)[0] + 1.0, to(4)[1] - 0.9, "dead", "mutedtext", "right")
    words(c, 0.3, 7.3, "The electron moves to the sulfur atom.", pos="right")
    c.segment((0.2, 3.75), (13.4, 3.75), color="light", width=0.8)
    name = "thiyl-radical-and-styrene"
    words(c, 0.3, 3.35, "It starts the next chain.", pos="right")
    d, at = scheme(c, name, 1, 0.75, 1.6, bond=0.8, group=(42,), glow=(41,))
    x = way(c, d.box[2] + 0.45, 1.9, 0.9)
    e, to = scheme(c, name, 2, x + 0.75, 1.6, bond=0.8, group=(42,), glow=(22,))
    lines(c, e.box[2] + 0.3, 2.1, ("a new chain", "with one unit"), "mutedtext", "right")
