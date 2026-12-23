"""O1, Chapter 4, fig:psh-account. Hydroxide and chloromethane: the electrons round each atom and the charges, before and after."""

from _o1_04 import outer, page, state, step, table, way

from chb.figlib import FULL, figure

H = 3.05
SIGN = {0: "0", 1: "$+1$", -1: "$-1$"}


@figure("o1-04-account-book", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A hydroxide ion and chloromethane with two arrows, then methanol and a chloride ion. The table below: each of "
            "the three atoms has 8 electrons around it before and after. The charge of oxygen goes from minus 1 to 0, that of "
            "carbon stays 0, that of chlorine goes from 0 to minus 1. All outer electrons: 22 and 22. All charges: minus 1 "
            "and minus 1.")
def account_book(c):
    page(c, FULL, H)
    m = step("hydroxide-and-chloromethane")
    a, b = m.states
    d, _ = state(c, m, 1, 0.5, 6.6, bond=1.0, letters=(3,))
    x = way(c, d.box[2] + 0.5, 6.6)
    state(c, m, 2, x + 0.5, 6.6, bond=1.0, letters=(3,))
    rows = [["", "before", "after"]]
    for name, n in (("oxygen: electrons around it", 2), ("carbon: electrons around it", 3), ("chlorine: electrons around it", 4)):
        rows.append([name, *(str(s.mol._around(s.index[n])) for s in (a, b))])
    for name, n in (("charge of oxygen", 2), ("charge of carbon", 3), ("charge of chlorine", 4)):
        rows.append([name, *(SIGN[s.mol.atoms[s.index[n]].charge] for s in (a, b))])
    rows += [["all outer electrons", str(outer(a.mol)), str(outer(b.mol))], ["all charges", SIGN[a.mol.charge], SIGN[b.mol.charge]]]
    y = table(c, 1.2, 5.25, (6.0, 2.5, 2.5), rows, 0.52)
    c.segment((1.2, y + 2 * 0.52), (12.2, y + 2 * 0.52), color="muted", width=0.6)
