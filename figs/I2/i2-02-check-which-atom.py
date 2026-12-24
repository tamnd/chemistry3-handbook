"""I2, Chapter 2, fig:lig-check-which-atom. Four ions with all their lone pairs, for the reader to mark."""

from _i2_02 import molecule, page, panel, put

from chb.figlib import FULL, figure


@figure("i2-02-check-which-atom", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Four ions with all lone pairs: thiocyanate with sulfur, carbon and nitrogen in a line; glycinate with a nitrogen and two oxygen atoms; "
            "the ion of glutamic acid with two acid groups and a nitrogen that carries three hydrogen atoms and a plus; carbonate with three oxygen atoms.")
def check_which_atom(c):
    page(c, FULL, 1.95)
    for x0, x1, name, words, b in ((0.1, 2.75, "thiocyanate", "thiocyanate", 0.75), (2.9, 5.95, "glycinate", "glycinate", 0.72),
                                   (6.1, 10.75, "hydrogen-l-glutamate-zwitterion", "ion of glutamic acid", 0.72),
                                   (10.9, 13.35, "carbonate", "carbonate", 0.78)):
        panel(c, x0, 0.15, x1, 4.8)
        put(c, molecule(name), ((x0 + x1) / 2, 2.85), bond=b, pairs="all")
        c.text(((x0 + x1) / 2, 0.6), r"\strut " + words, gap=0)
