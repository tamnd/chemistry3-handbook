"""O2, Chapter 2, fig:add-problem-sugars. Maltose and sucrose."""

from _o2_02 import FULL, both, figure, page, ring, say, sk

H = 2.9


@figure("o2-02-problem-two-sugars", size=(FULL, H), aspect="auto", kind="structure",
        alt="Maltose: two rings of six with an oxygen atom between them. The right ring has an OH group beside its ring oxygen atom. Sucrose: a ring of six and a ring of five with an oxygen atom "
            "between them. This oxygen atom sits at the carbon atom beside the ring oxygen atom in both rings.")
def two_sugars(c):
    page(c, FULL, H)
    sk(c, "beta-maltose", 3.5, 4.0, bond=0.62)
    sk(c, "sucrose", 10.3, 4.0, bond=0.62)
    say(c, 3.5, 0.4, "maltose")
    say(c, 10.3, 0.4, "sucrose")
    c.segment((6.9, 0.5), (6.9, 7.0), color="light", width=0.8)
