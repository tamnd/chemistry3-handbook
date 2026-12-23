"""A1, Chapter 13, fig:ubg-forgotten. Two budgets of one method on the strip of the verbs."""

from _a1_13 import ANALYTE, SMALL, STRUT, WRONG, W, page, strip, tint
from chb.figlib import FULL, figure

H = 2.05


@figure("a1-13-source-that-was-forgotten", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A strip of the seven verbs with one band above and one below. The upper band begins at the verb prepare and lists the mass, the flask, the burette, the standard and the end point: 0.5 percent. "
            "The lower band begins at the verb sample and adds ten handfuls, stones, water and what the acid did not reach: 12 percent.")
def forgotten(c):
    page(c, FULL, H)
    at = strip(c, 0.1, W - 0.35, 2.75, h=0.75)
    step = at["sample"] - at["ask"]
    for verb, y0, y1, colour, number, lines in (
            ("prepare", 3.5, 4.35, ANALYTE, "0.5 %", ("mass, flask, burette, standard, end point",)),
            ("sample", 0.75, 2.0, WRONG, "12 %", ("ten handfuls of a field, stones, water,", "what the acid did not reach, and the same five"))):
        a = at[verb] - step / 2
        c.rounded_rect(a, y0, W - 0.15, y1, 0.1, fill=tint(colour, 0.88), color=colour, width=1.1)
        for k, t in enumerate(lines):
            c.text(((a + W) / 2, (y0 + y1) / 2 + 0.44 * ((len(lines) - 1) / 2 - k)), STRUT + t)
        c.text((a - 0.12, (y0 + y1) / 2), STRUT + r"\textbf{" + number.replace("%", r"\%") + "}", pos="left", color=colour)
    c.text((at["prepare"] - step / 2, 4.75), STRUT + "begins at the balance", pos="right", color="mutedtext", size=SMALL)
    c.text((at["sample"] - step / 2, 0.38), STRUT + "begins at the field", pos="right", color="mutedtext", size=SMALL)
