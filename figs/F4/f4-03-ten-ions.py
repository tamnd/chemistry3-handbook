"""F4, Chapter 3, fig:sal-ten-ions. Ten ions of several atoms, with a place where you meet each."""

from _f4_ions import named
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

IONS = (("ammonium", "NH_4", 1, "ammonium", "fertiliser"), ("hydroxide", "OH", -1, "hydroxide", "drain cleaner"),
        ("nitrate", "NO_3", -1, "nitrate", "fertiliser"), ("nitrite", "NO_2", -1, "nitrite", "cured meat"),
        ("hypochlorite", "ClO", -1, "hypochlorite", "bleach"), ("carbonate", "CO_3", -2, "carbonate", "limestone"),
        ("hydrogencarbonate", "HCO_3", -1, "hydrogencarbonate", "baking soda"), ("sulfate", "SO_4", -2, "sulfate", "plaster"),
        ("phosphate", "PO_4", -3, "phosphate", "bones"), ("ethanoate", "CH_3CO_2", -1, "ethanoate", "from vinegar"))


@figure("f4-03-ten-ions", size=(FULL, 3.45), aspect="auto", kind="structure",
        alt="Ten ions with their Lewis structures, formulas, names and a place where you meet them. Ammonium, one "
            "positive charge, fertiliser. Hydroxide, bleach with hypochlorite, nitrate, nitrite, hydrogencarbonate and "
            "ethanoate have one negative charge, carbonate and sulfate two, phosphate three.")
def ten_ions(c):
    page(c, FULL, 3.45)
    for i, (name, sym, q, words, note) in enumerate(IONS):
        assert molecules.structure(f"structures/{name}.yaml").charge == q
        x, y = 1.3 + 2.7 * (i % 5), 7.65 - 4.4 * (i // 5)
        named(c, name, x, y, y - 1.55, sym, q, words, note, bond=0.7)
