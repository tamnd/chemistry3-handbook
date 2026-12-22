"""F4, Chapter 13, fig:wor-opening. Three packages and a bottle with four words, and the molecule that all of them mean."""

from _f4_label import bottle, packet
from _f4_skel import skeleton
from _f4_world import COUNT, MARK, MINUS, PLUS, STRUT, page

from chb.figlib import FULL, figure, molecules


@figure("f4-13-opening-four-packages", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Four packages round one drawing of a molecule. A packet from London, Zanzibrin, with the word paracetamol. A packet from "
            "Chicago, Okapidol, with the word acetaminophen. A cold remedy, Mistral Night, with APAP and two other substances. A "
            "bottle from a laboratory with N-(4-hydroxyphenyl)acetamide. Four lines lead to the same molecule.")
def opening_four_packages(c):
    page(c, FULL, 2.95)
    mid = (6.73, 3.75)
    skeleton(c, molecules.structure("structures/paracetamol.yaml"), mid, 0.72, color=MARK)
    packet(c, 0.15, 4.3, 3.5, 2.1, "Zanzibrin", [("paracetamol", False), ("500 mg", False)], PLUS, "London")
    packet(c, 0.15, 0.65, 3.5, 2.1, "Okapidol", [("acetaminophen", False), ("500 mg", False)], COUNT, "Chicago")
    packet(c, 9.8, 4.0, 3.5, 2.6, "Mistral Night", [("APAP 325 mg", False), ("for the cough", False), ("for the nose", False)], MINUS, "a cold remedy")
    x0, y0, x1, y1 = bottle(c, 11.55, 0.6, 3.5, 2.05, "#475569", 0.4)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 + 0.28), STRUT + "\\emph{N}-(4-hydroxy-")
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 - 0.25), STRUT + "phenyl)acetamide")
    c.text((11.55, 0.33), "a laboratory", color="mutedtext")
    for p, q in (((3.8, 5.2), (5.0, 4.7)), ((3.8, 1.7), (5.0, 2.8)), ((9.65, 5.2), (9.0, 4.95)), ((9.65, 1.7), (8.5, 2.8))):
        c.arrow(p, q, color="muted", width=1.0)
    c.text((6.73, 5.75), STRUT + "one substance")
