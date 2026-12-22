"""F4, Chapter 1, fig:nam-caustic. The labels of two bottles that people call soda, with their signal words and hazard
statements, as PubChem gives them (sodium hydroxide 14798, H314; sodium carbonate 10340, H319)."""

from _f4_label import bottle
from _f4_names import COUNT, MINUS, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ROWS = (("Caustic soda", "NaOH", "No. 1310-73-2", "DANGER", ("Causes severe skin burns", "and eye damage"), MINUS),
        ("Washing soda", "Na2CO3", "No. 497-19-8", "WARNING", ("Causes serious", "eye irritation"), COUNT))


@figure("f4-01-caustic-is-not-washing", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two bottles. The first label says caustic soda, NaOH, 1310-73-2, and its field for the hazard says: danger, causes "
            "severe skin burns and eye damage. The second says washing soda, Na2CO3, 497-19-8, and: warning, causes serious eye "
            "irritation.")
def caustic_is_not_washing(c):
    page(c, FULL, 2.35)
    for i, (name, formula, number, signal, says, colour) in enumerate(ROWS):
        x = 1.45 + 6.75 * i
        x0, _, x1, y1 = bottle(c, x, 0.35, 2.75, 4.6, colour, cap=0.45)
        mid = (x0 + x1) / 2
        c.text((mid, y1 - 0.6), STRUT + name)
        c.label((mid, y1 - 1.45), ch.tex(formula, ""), pos="center")
        c.text((mid, y1 - 2.3), STRUT + number)
        left = x + 1.5
        c.rounded_rect(left, 1.6, left + 3.6, 3.9, 0.1, fill=tint(colour, 0.88), color=colour, width=1.2)
        c.text((left + 1.8, 3.45), r"\strut\textbf{" + signal + "}", color=colour)
        for k, w in enumerate(says):
            c.text((left + 1.8, 2.75 - 0.55 * k), STRUT + w)
