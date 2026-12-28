"""Q2, Chapter 1, fig:pln-hole. A plan in which one of the seven parts is missing."""
from _q2_01 import FULL, figure, form, page

ENTRIES = (("Question", ("Is propane harder to turn about a C\u2013C bond than ethane?",)), ("Difference", ("top minus valley of propane, and top minus valley of ethane",)),
           ("Model", ("one molecule in empty space, 0 K, nuclei at rest",)), ("Method", ("B3LYP-D4 with cc-pVTZ for all four runs",)),
           ("Test", ("ethane, because its barrier has been measured",)), ("End", ("if ethane misses by more than 1 kJ/mol, I stop;", "files in the folder propane-turn")))


@figure("q2-01-check-find-the-hole", size=(FULL, 2.6), kind="drawing",
        alt="A filled form. Question: is propane harder to turn about a C-C bond than ethane? Difference: top minus valley of propane, and top minus valley of ethane. Model: one molecule in empty space, 0 kelvin, nuclei at rest. "
            "Method: B3LYP-D4 with cc-pVTZ for all four runs. Test: ethane, because its barrier has been measured. End: if ethane misses by more than 1 kilojoule per mole, I stop; files in the folder propane-turn.")
def hole(c):
    page(c, FULL, 2.6)
    form(c, 0.2, 0.2, 13.25, 6.4, ENTRIES, name=2.4)
