"""F4, Chapter 12, fig:smi-fill. The bonds that a reader of a line fills up with hydrogen, for the ten elements that need no brackets."""

from _f4_12 import MARK, mono, page, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.molecule import NORMAL, read

TEN = ("B", "C", "N", "O", "P", "S", "F", "Cl", "Br", "I")
assert set(TEN) == set(NORMAL)
SHOWN = ("C", "N", "O", "S")
FILLED = {"C": "CH4", "N": "NH3", "O": "H2O", "S": "H2S"}
assert all(read(s).atoms[0].h == min(NORMAL[s]) for s in TEN)


@figure("f4-12-hidden-hydrogen-rule", size=(FULL, 1.95), aspect="auto", kind="periodic-table",
        alt="Ten tiles with the elements that need no brackets and their usual numbers of bonds: B 3, C 4, N 3 or 5, O 2, P 3 or 5, S 2, 4 or 6, and "
            "F, Cl, Br and I 1. Under them four lines of one letter and what they mean: C is CH4, N is NH3, O is H2O, S is H2S.")
def hidden_hydrogen_rule(c):
    page(c, FULL, 1.95)
    for k, s in enumerate(TEN):
        x = 0.1 + 1.33 * k
        col = "ink" if s == "C" else el.word_colour(s)
        c.rounded_rect(x, 2.9, x + 1.23, 4.75, 0.1, fill=tint(col, 0.9), color=col, width=0.8)
        c.text((x + 0.615, 4.2), rf"\textbf{{{s}}}", color=col, size="large")
        words = " or ".join(str(n) for n in NORMAL[s]) if len(NORMAL[s]) < 3 else "2, 4, 6"
        c.text((x + 0.615, 3.35), rf"\strut {words}")
    c.text((0.1, 1.75), r"\strut So one letter is a whole molecule:", pos="right", gap=0)
    for k, s in enumerate(SHOWN):
        x = 0.6 + 3.35 * k
        c.text((x, 0.75), mono(s), size="Large", color="ink" if s == "C" else el.word_colour(s))
        c.arrow((x + 0.4, 0.75), (x + 1.1, 0.75), color=MARK, width=1.3)
        c.label((x + 1.3, 0.75), r"\mathrm{" + "".join(f"_{ch}" if ch.isdigit() else ch for ch in FILLED[s]) + "}", pos="right", size="normalsize")
