"""F4, Chapter 11, fig:han-oleic. Oleic acid with its Z double bond beside stearic acid."""

from _f4_11 import e_or_z, note, page
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-11-oleic-bends", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Above: stearic acid, a straight chain of 18 carbon atoms with COOH at its end. Below: oleic acid, with the same number of carbon "
            "atoms and a double bond in the middle. The chain has a bend there.")
def oleic(c):
    page(c, FULL, 2.3)
    straight, bent = molecules.structure("structures/stearic-acid.yaml"), molecules.structure("structures/oleic-acid.yaml")
    assert e_or_z(bent, 9, 10) == "Z" and straight.formula == "C18H36O2" and bent.formula == "C18H34O2"
    skeleton(c, straight, (5.6, 5.1), 0.55)
    skeleton(c, bent, (5.6, 2.2), 0.55)
    for y, name, words in ((5.1, "stearic acid", "melts at 69 °C"), (2.2, "oleic acid", "melts at 13 °C")):
        note(c, (12.1, y + 0.25), name, "ink")
        note(c, (12.1, y - 0.25), words)
