"""O2, Chapter 2, fig:add-which-water. The oxygen atom of the old C=O from ethanal to the water that leaves."""

from _o2_02 import FULL, NEW, OLD, both, figure, full, full_oh, page, say, sk

H = 2.1


@figure("o2-02-which-water-leaves", size=(FULL, H), aspect="auto", kind="structure",
        alt="Ethanal with an orange oxygen atom and ethanol with a blue one. In the hemiacetal the orange atom is in the OH group and the blue one is in the OR group. At the end the "
            "acetal has two blue oxygen atoms and the orange one is in the water.")
def which_water(c):
    page(c, FULL, H)
    y = 3.05
    a = sk(c, "ethanal", 1.0, y, bond=0.6)
    full(c, a.atom(3), colour=OLD)
    c.text((2.05, y), "$+$")
    w = sk(c, "ethanol", 3.2, y, bond=0.6, bare=(3,))
    full_oh(c, w.atom(3), colour=NEW)
    both(c, (4.45, y), 0.8)
    b = sk(c, "1-ethoxyethanol", 6.6, y, bond=0.6, bare=(3,))
    full_oh(c, b.atom(3), colour=OLD)
    full(c, b.atom(4), colour=NEW)
    both(c, (8.0, y), 0.8)
    d = sk(c, "1-1-diethoxyethane", 10.05, y, bond=0.6)
    full(c, d.atom(3), colour=NEW)
    full(c, d.atom(6), colour=NEW)
    c.text((11.7, y), "$+$")
    c.text((12.35, y), r"$\mathrm{H_2}$", pos="left", gap=0)
    full(c, (12.57, y), colour=OLD)
    say(c, 1.5, 0.75, "of the aldehyde", pos="center", colour=OLD)
    say(c, 3.75, 0.75, "of the alcohol", pos="center", colour=NEW)
    say(c, 6.6, 0.75, "the hemiacetal")
    say(c, 10.05, 0.75, "the acetal")
    say(c, 12.2, 0.75, "the water", colour=OLD)
