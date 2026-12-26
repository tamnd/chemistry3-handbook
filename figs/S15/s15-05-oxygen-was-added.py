"""S15, Chapter 5, fig:pct-oxygen-was-added. Eight magnesium atoms, and the same eight in magnesium oxide."""

from _s15 import MARK, page
from _s15_05 import WALL, ball, words

from chb.figlib import FULL, figure

METAL, OXIDE = 8 * WALL["Mg"], 8 * (WALL["Mg"] + WALL["O"])
assert (f"{METAL:.1f}", f"{OXIDE:.1f}", f"{OXIDE - METAL:.1f}") == ("194.5", "322.5", "128.0")


@figure("s15-05-oxygen-was-added", size=(FULL, 1.95), kind="particles",
        alt="Left: eight Mg balls in two lines, 194.5 u. An arrow with the words 8 O atoms come in, 128.0 u. Right: a block of eight Mg and eight O in turn, 322.5 u.")
def f(c):
    page(c, FULL, 1.95)
    for i in range(4):
        for j in range(2):
            ball(c, 1.1 + 0.82 * i, 2.35 + 0.82 * j, "Mg", r=0.4)
    words(c, 2.33, 1.45, ["8 Mg", "194.5 u"])
    c.arrow((4.7, 2.75), (8.4, 2.75), color=MARK, width=1.2)
    words(c, 6.55, 3.6, ["8 O atoms come in", "with 128.0 u"], color=MARK)
    for i in range(4):
        for j in range(4):
            mg = (i + j) % 2 == 0
            ball(c, 9.8 + 0.84 * i, 1.5 + 0.84 * j, "Mg" if mg else "O", r=0.42, charge=2 if mg else -2)
    words(c, 11.06, 0.7, ["8 Mg and 8 O", "322.5 u"])
