"""Q1, Chapter 1, fig:col-check-heavy. Four atoms of two partners, all drawn equally large."""

from _q1 import GREY, KINETIC, STRUT, TOTAL, page
from _q1_01 import A0

from chb.figlib import FULL, figure

ATOMS = (("A", "3+", "$-$", "lithium nucleus,\nelectron", 1 / 3), ("B", "+", "$-$", "positron,\nelectron", 2.0),
         ("C", "+", "$-$", "proton,\nmuon", 1 / 185.8), ("D", "+", "$-$", "proton,\nelectron", 1.0))
assert "".join(t[0] for t in sorted(ATOMS, key=lambda t: -t[4])) == "BDAC" and A0 > 0


@figure("q1-01-check-heavy-brother", size=(FULL, 2.1), kind="drawing", aspect="auto",
        alt="Four pairs of partners, each with a dashed line between them, all drawn with the same distance. A is a lithium nucleus "
            "with an electron, B a positron with an electron, C a proton with a muon, and D a proton with an electron.")
def heavy(c):
    page(c, FULL, 2.1)
    for k, (name, plus, minus, words, _) in enumerate(ATOMS):
        x = 1.75 + 3.32 * k
        c.text((x, 4.75), STRUT + name, pos="center")
        a, b = (x - 0.95, 3.2), (x + 0.95, 3.2)
        c.segment(a, b, color=GREY, width=0.8, dash="dashed")
        c.circle(a, 0.42, color=None, fill=TOTAL)
        c.text(a, plus, pos="center", color="white")
        c.circle(b, 0.42, color=KINETIC, width=1.2, fill="white")
        c.text(b, minus, pos="center", color=KINETIC)
        for j, w in enumerate(words.split("\n")):
            c.text((x, 1.75 - 0.6 * j), STRUT + w, pos="center")
