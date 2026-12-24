"""O2, Chapter 2, fig:add-error-rom. Left a wrong frame, with a strong base and a strong acid in one flask. Its arrow is not from a record. Right the frame
that belongs there."""

from _o2_02 import FULL, RIGHT, WRONG, bent, card, corner, cross, figure, flipped, hook, mol, page, record, say, sk, st, word

M = record("ethanal-and-ethanol-in-acid")
H = 2.55


@figure("o2-02-error-rom-minus-in-acid", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two frames with the word acid. Left, with a cross: an ion RO minus gives a pair to the carbon atom of ethanal with a proton on its oxygen atom. Right, with a hook: an "
            "ethanol molecule with its proton gives a pair to the same carbon atom.")
def rom(c):
    page(c, FULL, H)
    card(c, 0.05, 1.0, 6.6, 6.4, WRONG)
    card(c, 6.8, 1.0, 13.4, 6.4, RIGHT)
    d = sk(c, flipped(mol("protonated-ethanal")), 1.9, 3.6, bond=0.95, turn=-120)
    e = sk(c, flipped(mol("ethoxide")), 5.0, 3.0, bond=0.95)
    o, a = e.atom(3), d.atom(2)
    q = d.atom(3)
    bent(c, (o[0] - 0.25, o[1] + 0.05), (a[0] + 0.14, a[1] - 0.03), rise=-0.35)
    bent(c, (a[0] - 0.12, (a[1] + q[1]) / 2 - 0.05), (q[0] - 0.26, q[1] - 0.1), rise=0.3)
    st(c, M, 2, 10.0, 3.6, bond=0.95)
    corner(c, 6.5, 6.3, "acid")
    corner(c, 13.3, 6.3, "acid")
    cross(c, 0.5, 5.95, 0.2)
    hook(c, 7.25, 5.95, 0.24)
    say(c, 3.3, 0.5, "a strong base in a strong acid", colour=WRONG)
    say(c, 10.1, 0.5, "the alcohol as it is", colour=RIGHT)
