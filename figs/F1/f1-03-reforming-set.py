"""F1, Chapter 3, fig:bal-reforming-set. Three equations for five gases: two of them give the third."""

from _f1_03 import BLUE, GREEN, VIOLET, check, rank, table

from chb.figlib import FULL, figure

GASES = ("CH4", "H2O", "CO", "CO2", "H2")
FIRST, SECOND = ((-1, -1, 1, 0, 3), (0, -1, -1, 1, 1))
BOTH = tuple(a + b for a, b in zip(FIRST, SECOND, strict=True))
for nu in (FIRST, SECOND, BOTH):
    check(GASES, nu, ("C", "H", "O"))
assert BOTH == (-1, -2, 0, 1, 4)
assert 5 - rank(table(GASES, ("C", "H", "O"))) == 2


@figure("f1-03-reforming-set", size=(FULL, 2.3), kind="drawing",
        alt="A triangle of three states. Methane with two waters stands at the left. One arrow goes up to carbon monoxide, three hydrogens and one water. "
            "A second arrow goes down from there to carbon dioxide and four hydrogens. A third arrow goes straight from the first to the last.")
def reforming_set(c):
    boxes = (((2.4, 1.0), r"\mathrm{CH_4 + 2\,H_2O}"), ((10.0, 5.2), r"\mathrm{CO + 3\,H_2 + H_2O}"), ((17.6, 1.0), r"\mathrm{CO_2 + 4\,H_2}"))
    for (x, y), tex in boxes:
        c.rounded_rect(x - 2.5, y - 0.6, x + 2.5, y + 0.6, 0.15, color="ink", fill="white", width=1.1)
        c.label((x, y), tex, pos="center")
    c.arrow((3.6, 1.8), (8.4, 4.4), color=BLUE, width=1.6)
    c.arrow((11.6, 4.4), (16.4, 1.8), color=GREEN, width=1.6)
    c.arrow((5.1, 1.0), (14.9, 1.0), color=VIOLET, width=1.6)
    c.label((5.6, 3.5), r"\mathrm{CH_4 + H_2O \to CO + 3\,H_2}", pos="left", gap=2, color=BLUE)
    c.label((14.4, 3.5), r"\mathrm{CO + H_2O \to CO_2 + H_2}", pos="right", gap=2, color=GREEN)
    c.label((10, 0.35), r"\mathrm{CH_4 + 2\,H_2O \to CO_2 + 4\,H_2}", pos="center", color=VIOLET)
    c.view(-0.6, 20.6, -0.2, 6.0)
