"""F4, Chapter 2, fig:sym-problem-labels. Six labels, and seven formulas in the order of an index."""

from _f4_signs import MARK, STRUT, cut, page, tag

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LABELS = ("sodium hydrogencarbonate", "iron(III) oxide", "glucose", "propan-2-ol", "calcium hydroxide", "carbon dioxide")
INDEX = ("CHNaO3", "CO2", "C3H8O", "C6H12O6", "C9H8O4", "CaH2O2", "Fe2O3")


def hill(formula):
    """The place of a formula in the index: symbols by Hill and numbers as numbers."""
    a = dict(cut(formula))
    first = ["C", "H"] if "C" in a else []
    return [(s, a[s]) for s in [*(s for s in first if s in a), *sorted(s for s in a if s not in first)]]


assert list(INDEX) == sorted(INDEX, key=hill) and all(hill(f) == cut(f) for f in INDEX)


@figure("f4-02-problem-label-formula", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left six labels with the numbers 1 to 6: sodium hydrogencarbonate, iron(III) oxide, glucose, propan-2-ol, calcium "
            "hydroxide, carbon dioxide. On the right an index with the lines A to G: CHNaO3, CO2, C3H8O, C6H12O6, C9H8O4, CaH2O2, Fe2O3.")
def problem_label_formula(c):
    page(c, FULL, 2.3)
    for k, words in enumerate(LABELS):
        x, y = 0.05 + 4.3 * (k % 2), 3.95 - 1.9 * (k // 2)
        c.rounded_rect(x, y, x + 4.05, y + 1.55, 0.12, width=1.0, color="muted", fill="white")
        c.rounded_rect(x + 0.12, y + 0.95, x + 0.72, y + 1.43, 0.06, color=None, fill=MARK)
        c.text((x + 0.42, y + 1.19), rf"\textbf{{{k + 1}}}", color="white", size="footnotesize")
        c.text((x + 2.02, y + 0.5), STRUT + words)
    c.rounded_rect(9.1, 0.15, 13.3, 5.5, 0.1, width=1.0, color="muted", fill="white")
    for k, f in enumerate(INDEX):
        y = 5.08 - 0.75 * k
        c.text((9.6, y), rf"\textbf{{{'ABCDEFG'[k]}}}", color=MARK)
        c.label((10.4, y), ch.tex(f), pos="right", gap=0)
        if k:
            c.segment((9.3, y + 0.375), (13.1, y + 0.375), color="light", width=0.6)
