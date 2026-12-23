"""O1, Chapter 12, fig:rad-radical-lies-lower. The radical beside a double bond has two drawings, and its bond costs less."""

from _o1_12 import KIND, KJ, WRONG, page, state, step, words

from chb.figlib import FULL, figure

H = 2.7


@figure("o1-12-radical-lies-lower", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, two drawings of the radical of propene with an arrow with two heads between them: the single electron is on the left end in one "
            "and on the right end in the other. Right, four steps of energy from one line at the bottom: a primary C-H bond costs 423, a "
            "secondary one 413, a tertiary one 404, and one beside a double bond 372 kilojoules per mole.")
def radical_lies_lower(c):
    page(c, FULL, H)
    m = step("allyl-radical-two-drawings")
    d, _ = state(c, m, 1, 0.5, 3.6, bond=1.05)
    x = d.box[2] + 0.35
    c.path([(x, 3.6), (x + 0.85, 3.6)], color="ink", width=0.8, arrow="<->")
    e, _ = state(c, m, 2, x + 1.2, 3.6, bond=1.05)
    words(c, (d.box[0] + e.box[2]) / 2, 1.5, "one radical, two drawings")
    y = lambda kj: 1.2 + (kj - 360) * 0.075
    rows = [("primary-H", "primary", KIND["primary"]), ("secondary-H", "secondary", KIND["secondary"]), ("tertiary-H", "tertiary", KIND["tertiary"]),
            ("allylic-H", "beside C=C", WRONG)]
    c.path([(8.0, 0.75), (8.0, 6.5)], color="ink", width=0.8, arrow="->")
    for v in range(360, 431, 20):
        c.segment((8.0, y(v)), (7.9, y(v)), color="ink", width=0.8)
        words(c, 7.78, y(v), str(v), pos="left")
    for name, t, colour in rows:
        c.segment((8.35, y(KJ[name])), (9.95, y(KJ[name])), color=colour, width=2.2)
        words(c, 10.1, y(KJ[name]), f"{KJ[name]} {t}", colour, pos="right")
    words(c, 10.5, 0.35, "cost of the C-H bond in kJ/mol")
