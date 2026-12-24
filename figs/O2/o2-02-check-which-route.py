"""O2, Chapter 2, fig:add-check-route. Four frames without the word acid or base. Frame D is wrong on purpose, so its arrows are not from a record."""

from _o2_02 import FULL, bent, card, figure, flipped, mol, page, record, sk, st, tag

BASE, ACID = record("hydroxide-and-ethanal"), record("ethanal-acid-water")
H = 3.1


@figure("o2-02-check-which-route", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames. A: water gives a pair to the carbon atom of ethanal with a proton on its oxygen atom. B: a hydroxide ion gives a pair to the carbon atom of "
            "ethanal. C: an oxygen atom with a negative charge takes a proton from water. D: a hydroxide ion gives a pair to the carbon atom of ethanal with a proton on "
            "its oxygen atom.")
def which_route(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABCD"):
        x0, y0 = 0.05 + 6.75 * (k % 2), 4.05 if k < 2 else 0.1
        card(c, x0, y0, x0 + 6.6, y0 + 3.75)
        tag(c, x0 + 0.4, y0 + 3.35, letter)
        m = (x0 + 3.4, y0 + 1.8)
        if letter == "D":
            d = sk(c, flipped(mol("protonated-ethanal")), m[0] - 0.4, m[1], bond=0.85, turn=-120)
            o, a = d.atom(3), d.atom(2)
            q = (a[0] + 1.75, a[1] - 0.5)
            c.text(q, r"$\mathrm{HO}^{-}$")
            bent(c, (q[0] - 0.42, q[1] + 0.05), (a[0] + 0.12, a[1] - 0.03), rise=-0.32)
            bent(c, (a[0] - 0.12, (a[1] + o[1]) / 2 - 0.05), (o[0] - 0.26, o[1] - 0.1), rise=0.3)
        else:
            st(c, *{"A": (ACID, 2), "B": (BASE, 1), "C": (BASE, 2)}[letter], *m, bond=0.85)
